#!/usr/bin/env python3
"""Exporta uma árvore em JSON para GEDCOM 5.5.1.

Uso: python json_para_gedcom.py arvore.json arvore.ged [--incluir-vivos]

Por defeito omite pessoas possivelmente vivas (sem óbito e nascidas há menos de 100 anos, ou sem
datas e sem filho nascido há mais de 100 anos). --incluir-vivos desliga a proteção.
                (para partilhar sem expor pessoas possivelmente vivas).
Só usa a biblioteca padrão.
"""
import datetime
import json
import re
import sys

MESES = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
CERTEZA = {"orig": "provada no original", "prov": "provada", "indice": "só em índice/transcrição",
           "prob": "provável", "hip": "hipótese", "duv": "em dúvida", "refut": "refutada"}


def data_ged(valor):
    if isinstance(valor, dict):
        valor = valor.get("data")
    if not valor:
        return None
    s = str(valor).strip()
    prefixo = "ABT " if re.search(r"c\.|cerca|~", s, re.I) else ""
    m = re.search(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", s)
    if not m:
        return None
    a, mes, dia = m.groups()
    partes = []
    if dia:
        partes.append(str(int(dia)))
    if mes:
        partes.append(MESES[int(mes) - 1])
    partes.append(a)
    return prefixo + " ".join(partes)


def separar_nome(nome, apelido=None):
    """Nome próprio e apelido para o GEDCOM. Por defeito o apelido é a última palavra
    (com «Júnior», «Filho», «Neto», as duas últimas); o campo `apelido` manda mais."""
    if apelido and nome.endswith(apelido):
        return nome[: -len(apelido)].strip(), apelido
    partes = nome.split()
    n = 2 if len(partes) > 2 and partes[-1] in ("Júnior", "Junior", "Filho", "Neto", "Sobrinho") else 1
    if len(partes) <= n:
        return nome, ""
    return " ".join(partes[:-n]), " ".join(partes[-n:])


def linhas_texto(nivel, tag, texto):
    """Parte texto longo em CONT/CONC (máx. ~200 caracteres por linha)."""
    out = []
    for i, bloco in enumerate(str(texto).splitlines() or [""]):
        pedacos = [bloco[k:k + 200] for k in range(0, len(bloco), 200)] or [""]
        for j, pedaco in enumerate(pedacos):
            if i == 0 and j == 0:
                out.append(f"{nivel} {tag} {pedaco}")
            elif j == 0:
                out.append(f"{nivel + 1} CONT {pedaco}")
            else:
                out.append(f"{nivel + 1} CONC {pedaco}")
    return out


def _ano(p):
    m = re.search(r"(\d{4})", str((p.get("nascimento") or {}).get("data", "")))
    return int(m.group(1)) if m else None


def possivelmente_vivo(p, pessoas=None):
    """Na dúvida, trata como vivo. Sem óbito: vivo se nasceu há menos de 100 anos; sem data de
    nascimento, só é dado como falecido se tiver um descendente nascido há mais de 100 anos."""
    if p.get("obito"):
        return False
    hoje = datetime.date.today().year
    a = _ano(p)
    if a is not None:
        return hoje - a < 100
    if pessoas:
        fila, vistos = [p.get("id")], set()
        while fila:  # filhos, netos, ...
            pid = fila.pop()
            for q in pessoas.values():
                if pid in (q.get("pai"), q.get("mae")) and q.get("id") not in vistos:
                    vistos.add(q.get("id"))
                    fila.append(q.get("id"))
                    aq = _ano(q)
                    if aq is not None and hoje - aq >= 100:
                        return False
    return True


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    so_falecidos = "--incluir-vivos" not in sys.argv  # por defeito, protege pessoas possivelmente vivas
    if len(args) != 2:
        print(__doc__)
        sys.exit(1)
    with open(args[0], encoding="utf-8") as f:
        dados = json.load(f)
    if isinstance(dados, dict):
        dados = dados.get("pessoas", [])
    pessoas = {p["id"]: p for p in dados}
    omitidos = {pid for pid, p in pessoas.items() if so_falecidos and possivelmente_vivo(p, pessoas)}

    ids = {pid: f"@I{n}@" for n, pid in enumerate(pessoas, 1)}
    familias = {}  # (pai, mae) -> {"id", "filhos", "casamento"}

    def familia(pai, mae):
        chave = (pai, mae)
        if chave not in familias:
            familias[chave] = {"id": f"@F{len(familias) + 1}@", "filhos": [], "casamento": None}
        return familias[chave]

    for pid, p in pessoas.items():
        if pid in omitidos:
            continue
        pai = p.get("pai") if p.get("pai") in pessoas and p.get("pai") not in omitidos else None
        mae = p.get("mae") if p.get("mae") in pessoas and p.get("mae") not in omitidos else None
        if p.get("certeza_pai") == "refut":
            pai = None  # ligação refutada: fica só na nota
        if p.get("certeza_mae") == "refut":
            mae = None
        if pai or mae:
            familia(pai, mae)["filhos"].append(pid)
        for c in p.get("casamento", []) or []:
            conj = c.get("conjuge")
            if conj in pessoas and conj not in omitidos:
                h, m = (pid, conj) if p.get("sexo") == "M" else (conj, pid)
                fam = familia(h, m)
                fam["casamento"] = fam["casamento"] or c

    fams_de = {}
    famc_de = {}
    for (pai, mae), fam in familias.items():
        for pessoa in (pai, mae):
            if pessoa:
                fams_de.setdefault(pessoa, []).append(fam["id"])
        for filho in fam["filhos"]:
            famc_de[filho] = fam["id"]

    out = ["0 HEAD", "1 SOUR genealogia-portuguesa", "1 GEDC", "2 VERS 5.5.1", "2 FORM LINEAGE-LINKED",
           "1 CHAR UTF-8", f"1 DATE {data_ged(datetime.date.today().isoformat())}"]

    for pid, p in pessoas.items():
        if pid in omitidos:
            continue
        out.append(f"0 {ids[pid]} INDI")
        nome = p.get("nome", "?")
        proprio, apelido = separar_nome(nome, p.get("apelido"))
        out.append(f"1 NAME {proprio} /{apelido}/" if apelido else f"1 NAME {nome}")
        if p.get("sexo") in ("M", "F"):
            out.append(f"1 SEX {p['sexo']}")
        for tag, campo in (("BIRT", "nascimento"), ("DEAT", "obito")):
            ev = p.get(campo)
            if ev:
                if campo == "nascimento" and ev.get("tipo") == "batismo":
                    tag = "BAPM"
                out.append(f"1 {tag}")
                d = data_ged(ev)
                if d:
                    out.append(f"2 DATE {d}")
                if ev.get("local"):
                    out.append(f"2 PLAC {ev['local']}")
        if p.get("oficio"):
            out.append(f"1 OCCU {p['oficio']}")
        if p.get("sitio"):
            out.append(f"1 RESI")
            out.append(f"2 PLAC {p['sitio']}")
        for facto in p.get("factos", []) or []:
            if facto.get("fonte"):
                out.extend(linhas_texto(1, "SOUR", facto["fonte"]))
                if facto.get("texto"):
                    out.extend(linhas_texto(2, "NOTE", facto["texto"]))
        nota = []
        for campo, rotulo in (("certeza_pai", "ao pai"), ("certeza_mae", "à mãe")):
            if p.get(campo):
                nota.append(f"Ligação {rotulo}: {CERTEZA.get(p[campo], p[campo])}.")
        for c in p.get("curiosidades", []) or []:
            nota.append(f"Curiosidade: {c}")
        if p.get("notas"):
            nota.append(p["notas"])
        if nota:
            out.extend(linhas_texto(1, "NOTE", " ".join(nota)))
        if pid in famc_de:
            out.append(f"1 FAMC {famc_de[pid]}")
        for f_id in fams_de.get(pid, []):
            out.append(f"1 FAMS {f_id}")

    for (pai, mae), fam in familias.items():
        out.append(f"0 {fam['id']} FAM")
        if pai:
            out.append(f"1 HUSB {ids[pai]}")
        if mae:
            out.append(f"1 WIFE {ids[mae]}")
        c = fam["casamento"]
        if c:
            out.append("1 MARR")
            d = data_ged(c)
            if d:
                out.append(f"2 DATE {d}")
            if c.get("local"):
                out.append(f"2 PLAC {c['local']}")
        for filho in fam["filhos"]:
            out.append(f"1 CHIL {ids[filho]}")

    out.append("0 TRLR")
    with open(args[1], "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(f"GEDCOM escrito: {args[1]} ({len(pessoas) - len(omitidos)} pessoas, "
          f"{len(familias)} famílias, {len(omitidos)} omitidas por privacidade)")
    if omitidos:
        print(f"{len(omitidos)} pessoa(s) possivelmente viva(s) ficaram de fora. Para uso só teu, junta --incluir-vivos.")
    print("Aviso: a proteção só omite as pessoas dadas como possivelmente vivas. Revê as notas e fontes dos falecidos (podem citar vivos) antes de partilhar.")


if __name__ == "__main__":
    main()
