#!/usr/bin/env python3
"""Auditoria de coerência de uma árvore genealógica em JSON.

Uso: python auditoria_arvore.py arvore.json

Formato: lista de pessoas (ou {"pessoas": [...]}) com os campos descritos em
references/provas-e-organizacao.md. Só usa a biblioteca padrão.
"""
import json
import re
import sys
from collections import defaultdict


VALIDOS = {"orig", "indice", "prob", "hip", "duv", "refut", "prov"}


def ano(valor):
    """Extrai o ano de '1781', '1781-03-02', 'c. 1781', {'data': ...}. Devolve (ano, aproximado)."""
    if isinstance(valor, dict):
        valor = valor.get("data")
    if not valor:
        return None, False
    s = str(valor)
    m = re.search(r"(\d{4})", s)
    if not m:
        return None, False
    aprox = bool(re.search(r"c\.|cerca|~|\?|ant|dep", s, re.I))
    return int(m.group(1)), aprox


def carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    if isinstance(dados, dict):
        dados = dados.get("pessoas", [])
    return {p["id"]: p for p in dados}


def anos_casamento(p):
    return [a for a, _ in (ano(c) for c in p.get("casamento", []) or []) if a]


def auditar(pessoas):
    avisos = []
    def aviso(nivel, pid, msg):
        avisos.append((nivel, pid, msg))

    for pid, p in pessoas.items():
        nasc, nasc_aprox = ano(p.get("nascimento"))
        obito, _ = ano(p.get("obito"))
        casam = anos_casamento(p)

        # Referências partidas
        for campo in ("pai", "mae"):
            ref = p.get(campo)
            if ref and ref not in pessoas:
                aviso("ERRO", pid, f"{campo} '{ref}' não existe no ficheiro")
        for c in p.get("casamento", []) or []:
            conj = c.get("conjuge")
            if conj and conj not in pessoas:
                aviso("ERRO", pid, f"cônjuge '{conj}' não existe no ficheiro")

        # Cronologia da própria pessoa
        if nasc and obito and obito < nasc:
            aviso("ERRO", pid, f"óbito ({obito}) antes do nascimento ({nasc})")
        for a in casam:
            if nasc and a < nasc:
                aviso("ERRO", pid, f"casamento ({a}) antes do nascimento ({nasc})")
            elif nasc and a - nasc < 12:
                aviso("AVISO", pid, f"casou com {a - nasc} anos")
            if obito and a > obito:
                aviso("ERRO", pid, f"casamento ({a}) depois do óbito ({obito})")
        if nasc and obito and obito - nasc > 105:
            aviso("AVISO", pid, f"viveu {obito - nasc} anos — confirmar")

        # Relação com os pais
        for campo, minimo, maximo in (("pai", 14, 75), ("mae", 13, 52)):
            ref = pessoas.get(p.get(campo) or "")
            if not ref or p.get(f"certeza_{campo}") == "refut":
                continue
            pnasc, _ = ano(ref.get("nascimento"))
            pobito, _ = ano(ref.get("obito"))
            if nasc and pnasc:
                idade = nasc - pnasc
                if idade < 0:
                    aviso("ERRO", pid, f"{campo} ({ref['id']}) nasceu depois do filho")
                elif idade < minimo or idade > maximo:
                    aviso("AVISO", pid, f"{campo} tinha {idade} anos ao nascimento — confirmar")
            if nasc and pobito:
                limite = pobito + (1 if campo == "pai" else 0)
                if nasc > limite:
                    aviso("ERRO", pid, f"nasceu ({nasc}) depois da morte {'do pai' if campo == 'pai' else 'da mãe'} ({pobito})")
            # Gerações em falta
            pcasam = anos_casamento(ref)
            if casam and pcasam and min(casam) - min(pcasam) > 60:
                aviso("AVISO", pid, f"casou {min(casam) - min(pcasam)} anos depois dos pais — falta uma geração?")
            # Sexo
            sexo_esperado = "M" if campo == "pai" else "F"
            if ref.get("sexo") and ref["sexo"] != sexo_esperado:
                aviso("ERRO", pid, f"{campo} ({ref['id']}) tem sexo '{ref['sexo']}'")

        # Graus de certeza e níveis de prova
        factos = p.get("factos", []) or []
        niveis = {f.get("nivel") for f in factos}
        grupos = {f.get("grupo") or f.get("fonte") for f in factos if f.get("grupo") or f.get("fonte")}
        for campo in ("certeza_pai", "certeza_mae"):
            cod = p.get(campo)
            if not cod:
                continue
            if cod not in VALIDOS:
                aviso("AVISO", pid, f"{campo}='{cod}' não é um código conhecido ({', '.join(sorted(VALIDOS))})")
            if cod == "prov":
                aviso("AVISO", pid, f"{campo}='prov' é o código antigo: usa 'orig' (visto na imagem) ou 'indice'")
            if cod in ("orig", "prov") and factos and "imagem" not in niveis:
                aviso("AVISO", pid, f"{campo} está como provado no original, mas nenhum facto tem nivel 'imagem'")
            if cod in ("orig", "prov") and not factos:
                aviso("AVISO", pid, f"{campo} está como provado, mas a pessoa não tem factos com fonte")
            if cod == "prob" and len(grupos) < 2:
                aviso("AVISO", pid, f"{campo}='prob' com menos de dois grupos de prova independentes")

        # Ligação a si próprio / ao irmão
        if p.get("pai") == pid or p.get("mae") == pid:
            aviso("ERRO", pid, "é pai/mãe de si próprio")

    # Possíveis duplicados
    por_nome = defaultdict(list)
    for pid, p in pessoas.items():
        por_nome[" ".join(p.get("nome", "").lower().split())].append(pid)
    for nome, ids in por_nome.items():
        if len(ids) < 2 or not nome:
            continue
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                a, b = pessoas[ids[i]], pessoas[ids[j]]
                na, _ = ano(a.get("nascimento"))
                nb, _ = ano(b.get("nascimento"))
                # Dois homónimos sem pais registados não são "os mesmos pais": numa árvore real
                # isso dava dezenas de falsos duplicados. Exige-se pelo menos um pai conhecido.
                mesmos_pais = ((a.get("pai"), a.get("mae")) == (b.get("pai"), b.get("mae"))
                               and (a.get("pai") or a.get("mae")))
                datas_perto = na and nb and abs(na - nb) <= 2
                if mesmos_pais and (datas_perto or not (na and nb)):
                    aviso("AVISO", f"{ids[i]} / {ids[j]}",
                          "mesmo nome e mesmos pais — duplicado, ou irmão que morreu em criança?")

    return avisos


def antepassados(pessoas, raiz):
    """Conta quantas vezes cada antepassado aparece acima de `raiz`."""
    contagem = defaultdict(int)
    pilha = [raiz]
    while pilha:
        atual = pessoas[pilha.pop()]
        for campo in ("pai", "mae"):
            ref = atual.get(campo)
            if ref in pessoas:
                contagem[ref] += 1
                pilha.append(ref)
    return contagem


def colapso(pessoas):
    """Escolhe como raiz a pessoa com mais antepassados e devolve os que entram mais de uma vez."""
    melhor, contagem_melhor = None, {}
    for pid in pessoas:
        c = antepassados(pessoas, pid)
        if len(c) > len(contagem_melhor):
            melhor, contagem_melhor = pid, c
    return melhor, {pid: n for pid, n in contagem_melhor.items() if n > 1}


def main():
    if len([a for a in sys.argv[1:] if a != "--todos"]) != 1:
        print(__doc__)
        sys.exit(1)
    pessoas = carregar([a for a in sys.argv[1:] if a != "--todos"][0])
    avisos = auditar(pessoas)
    certezas = defaultdict(int)
    for p in pessoas.values():
        for campo in ("certeza_pai", "certeza_mae"):
            if p.get(campo):
                certezas[p[campo]] += 1

    print(f"Pessoas: {len(pessoas)}")
    print("Ligações por grau de certeza: " +
          (", ".join(f"{k}={v}" for k, v in sorted(certezas.items())) or "nenhuma registada"))
    erros = [a for a in avisos if a[0] == "ERRO"]
    print(f"Erros: {len(erros)}   Avisos: {len(avisos) - len(erros)}\n")
    # Numa árvore real o mesmo aviso repete-se centenas de vezes e esconde os poucos que importam.
    # Por isso agrupa-se por tipo e mostram-se exemplos; --todos imprime a lista inteira.
    todos = "--todos" in sys.argv
    ordenados = sorted(avisos, key=lambda a: (a[0] != "ERRO", str(a[1])))
    def linha(nivel, pid, msg):
        nome = pessoas.get(pid, {}).get("nome", "")
        return f"[{nivel}] {pid} {('(' + nome + ')') if nome else ''}: {msg}"
    if todos:
        for nivel, pid, msg in ordenados:
            print(linha(nivel, pid, msg))
    else:
        tipos = defaultdict(list)
        for nivel, pid, msg in ordenados:
            chave = (nivel, re.sub(r"'[^']*'", "'…'", msg))
            tipos[chave].append((nivel, pid, msg))
        for (nivel, chave), itens in sorted(tipos.items(), key=lambda x: -len(x[1])):
            print(f"[{nivel}] {len(itens)}x  {chave}")
            for a in itens[:3]:
                print("    " + linha(*a))
            if len(itens) > 3:
                print(f"    … mais {len(itens) - 3}. Para ver todos: --todos")
            print()

    raiz, repetidos = colapso(pessoas)
    if repetidos:
        print(f"\nColapso de árvore acima de {raiz} ({pessoas[raiz].get('nome', '')}) "
              "— antepassados que entram mais de uma vez:")
        for pid, n in sorted(repetidos.items(), key=lambda x: -x[1]):
            print(f"  {pid} ({pessoas[pid].get('nome', '')}): {n} vezes")
    sem_pais = [pid for pid, p in pessoas.items() if not p.get("pai") and not p.get("mae")]
    print(f"\nPontas da árvore (sem pai nem mãe registados): {len(sem_pais)}")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
