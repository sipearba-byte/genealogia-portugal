#!/usr/bin/env python3
"""Compara duas transcrições do mesmo assento (leituras cegas de dois modelos).

Uso:
    python comparar_leituras.py leitura_a.txt leitura_b.txt

Escreve as divergências, palavra a palavra, e marca sempre como ATENÇÃO:
nomes próprios (palavras com maiúscula), números/datas e abreviaturas (palavras com ponto),
mesmo quando as duas leituras concordam. Serve para decidir o que rever à vista; não decide qual
leitura está certa.
"""
import difflib
import re
import sys

PALAVRA = re.compile(r"\S+")


def eh_nome(p):
    return p[:1].isupper() and not p.isupper() and len(p) > 1


def eh_numero(p):
    return bool(re.search(r"\d", p)) or p.lower().strip(",.;") in {
        "um", "dous", "dois", "tres", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez",
        "onze", "doze", "treze", "vinte", "trinta", "quarenta", "cincoenta", "sessenta", "setenta",
        "oitenta", "noventa", "cem", "mil", "seiscentos", "setecentos", "oitocentos", "novecentos"}


def eh_abreviatura(p):
    return bool(re.search(r"\w\.\w*$|\w\.$", p)) and len(p) <= 8 or bool(re.search(r"[A-Za-z]{1,3}\.[a-z]{0,2}$", p))


def classificar(p):
    tags = []
    if eh_nome(p):
        tags.append("nome")
    if eh_numero(p):
        tags.append("número")
    if eh_abreviatura(p):
        tags.append("abreviatura")
    return tags


def comparar(texto_a, texto_b):
    a = PALAVRA.findall(texto_a)
    b = PALAVRA.findall(texto_b)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    divergencias = []
    atencao = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for p in a[i1:i2]:
                t = classificar(p)
                if t:
                    atencao.append((p, "/".join(t)))
        else:
            divergencias.append((op, " ".join(a[i1:i2]), " ".join(b[j1:j2])))
    return divergencias, atencao


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    ta = open(argv[1], encoding="utf-8").read()
    tb = open(argv[2], encoding="utf-8").read()
    div, att = comparar(ta, tb)
    print(f"Divergências: {len(div)}")
    for op, x, y in div:
        marca = "ATENÇÃO " if any(classificar(w) for w in (x + " " + y).split()) else ""
        print(f"- {marca}[{op}] A: {x or '(nada)'}  |  B: {y or '(nada)'}")
    print(f"\nConcordam, mas rever à vista (nomes, números, abreviaturas): {len(att)}")
    vistos = set()
    for p, t in att:
        if (p, t) not in vistos:
            vistos.add((p, t))
            print(f"- {p}  ({t})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
