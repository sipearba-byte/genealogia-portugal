#!/usr/bin/env python3
"""Gera uma família INVENTADA (nomes, datas e documentos são todos falsos) para demonstrar a árvore.

Não representa nenhuma família real. Usa-se para a página de exemplo e para as imagens do README.
Determinístico: o mesmo resultado em cada execução.

Uso: python gerar_familia_inventada.py saida.json
"""
import json
import random
import sys

R = random.Random(2026)
HOMENS = ["Manuel", "João", "António", "José", "Francisco", "Pedro", "Joaquim", "Gaspar", "Baltazar", "Agostinho",
          "Nicolau", "Jerónimo", "Bernardo", "Domingos", "Luís", "Vicente", "Tomás", "Henrique", "Alberto", "Rui"]
MULHERES = ["Maria", "Ana", "Joana", "Isabel", "Catarina", "Francisca", "Teresa", "Rosa", "Luísa", "Antónia",
            "Margarida", "Brígida", "Leonor", "Filipa", "Mariana", "Violante", "Júlia", "Helena", "Conceição", "Olívia"]
APELIDOS = ["Teixeira", "Andrade", "Vasconcelos", "Ornelas", "Camacho", "Nunes", "Carreira", "Abreu", "Caldeira",
            "Sardinha", "Mendonça", "Figueira", "Calaça", "Baptista", "Rebelo", "Quintal", "Nóbrega", "Fernandes",
            "Pereira", "Ribeiro", "Pinto", "Moniz", "Henriques", "Câmara", "Lomelino", "Gouveia", "Vieira", "Cardoso"]
LOCAIS = ["Estreito de Câmara de Lobos", "Campanário", "Calheta", "Ponta do Sol", "Ribeira Brava", "Câmara de Lobos",
          "Jardim da Serra", "Santo António (Funchal)", "Camacha", "Santana", "São Vicente", "Machico", "Arco da Calheta"]
SITIOS = ["Fajã", "Lombada", "Covão", "Terra Chã", "Fontes", "Pomar", "Ribeira Grande", "Achada", "Eira", "Caminho Novo",
          "Barreiros", "Lapa", "Serra de Água"]
OFICIOS_H = ["lavrador", "jornaleiro", "pedreiro", "carpinteiro", "tanoeiro", "caseiro", "alfaiate", "sapateiro", "pescador",
             "ferreiro", "moleiro"]
OFICIOS_M = ["bordadeira", "tecedeira", "criada de servir", "lavradeira", "doméstica", "costureira"]

pessoas = []
usados = set()
n = [0]


def nome(sexo, apelido=None):
    for _ in range(100):
        pri = R.choice(HOMENS if sexo == "M" else MULHERES)
        ap = apelido or " ".join(R.sample(APELIDOS, 2))
        s = f"{pri} {ap}"
        if s not in usados:
            usados.add(s)
            return s
    raise RuntimeError


def nova(sexo, ano, ger, lado, apelido=None, local=None):
    n[0] += 1
    nm = nome(sexo, apelido)
    p = {"id": f"p{n[0]:03d}", "nome": nm, "sexo": sexo, "_ger": ger, "_lado": lado}
    loc = local or R.choice(LOCAIS)
    p["nascimento"] = {"data": f"{ano}-{R.randint(1, 12):02d}-{R.randint(1, 28):02d}", "local": loc, "tipo": "batismo" if ano < 1911 else "registo civil"}
    idade = R.randint(38, 91)
    if ano + idade <= 2024 and ano < 1938:
        p["obito"] = {"data": f"{ano + idade}-{R.randint(1, 12):02d}-{R.randint(1, 28):02d}", "local": R.choice([loc, loc, R.choice(LOCAIS)])}
    p["oficio"] = R.choice(OFICIOS_H if sexo == "M" else OFICIOS_M) if ano < 2000 else ""
    if ano < 1960 and R.random() < 0.7:
        p["sitio"] = "sítio da " + R.choice(SITIOS) if R.random() < 0.5 else "sítio do " + R.choice(SITIOS)
    pessoas.append(p)
    return p


def certeza(ger):
    if ger <= 3:
        return "orig"
    if ger <= 5:
        return R.choice(["orig", "orig", "indice"])
    if ger <= 7:
        return R.choice(["indice", "prob", "prob"])
    return R.choice(["prob", "hip", "duv"])


def fonte(p, tipo):
    ano = p["nascimento"]["data"][:4]
    if tipo == "batismo":
        return f"{p['nascimento']['local']}, Batismos {ano[:3]}0-{ano[:3]}9, imagem {R.randint(8, 240)} (exemplo inventado)"
    return f"{p['nascimento']['local']}, Casamentos {ano[:3]}0-{ano[:3]}9, imagem {R.randint(8, 150)} (exemplo inventado)"


def parar(ger):
    return R.random() < {0: 0, 1: 0, 2: 0, 3: 0.03, 4: 0.12, 5: 0.22, 6: 0.32, 7: 0.45, 8: 0.62}.get(ger, 1.0)


estado = {"colapso": False}


def ligar(filho, ger, lado):
    """Cria os pais do filho (ou deixa a linha parar)."""
    a = int(filho["nascimento"]["data"][:4])
    if ger >= 9 or parar(ger):
        filho["_fim"] = True
        return
    if ger == 5 and lado == "m" and not estado.get("exposto"):
        estado["exposto"] = True
        filho["_fim"] = True
        filho["notas"] = "EXEMPLO: batizado como exposto, sem pais conhecidos. A linha pára aqui até aparecer outro documento (por exemplo, uma ama ou uma dispensa)."
        filho["curiosidades"] = ["Foi deixado à porta de uma casa na noite de Natal; ficou a viver com quem o criou."]
        return
    if ger == 4 and lado == "p" and not estado["colapso"]:
        estado["colapso"] = True
        # primos direitos que casam: avô comum S, filhos C1 e C2
        s_pai = nova("M", 1792, 7, "p", apelido="Quintal Rebelo", local="Calheta")
        s_mae = nova("F", 1796, 7, "p", apelido="Nóbrega Lomelino", local="Calheta")
        c1 = nova("F", 1822, 6, "p", apelido="Quintal Nóbrega", local="Calheta")
        c2 = nova("M", 1826, 6, "p", apelido="Quintal Nóbrega", local="Calheta")
        for c in (c1, c2):
            c["pai"], c["mae"] = s_pai["id"], s_mae["id"]
            c["certeza_pai"] = c["certeza_mae"] = "indice"
        s_pai["_fim"] = s_mae["_fim"] = True
        s_pai["casamento"] = [{"data": "1819-05-09", "conjuge": s_mae["id"], "local": "Calheta"}]
        w1 = nova("M", 1820, 6, "p", apelido="Ornelas Camacho", local="Arco da Calheta")
        w2 = nova("F", 1829, 6, "p", apelido="Andrade Pinto", local="Ponta do Sol")
        x = nova("M", 1848, 5, "p", local="Calheta")
        y = nova("F", 1852, 5, "p", local="Ponta do Sol")
        x["pai"], x["mae"], y["pai"], y["mae"] = w1["id"], c1["id"], c2["id"], w2["id"]
        x["certeza_pai"] = x["certeza_mae"] = y["certeza_pai"] = y["certeza_mae"] = "orig"
        c1["casamento"] = [{"data": "1846-02-02", "conjuge": w1["id"], "local": "Calheta"}]
        c2["casamento"] = [{"data": "1850-11-20", "conjuge": w2["id"], "local": "Ponta do Sol"}]
        filho["pai"], filho["mae"] = x["id"], y["id"]
        filho["certeza_pai"] = filho["certeza_mae"] = "orig"
        x["casamento"] = [{"data": f"{a - 1}-06-10", "conjuge": y["id"], "local": "Ponta do Sol"}]
        x["curiosidades"] = ["Casou com a prima direita; precisaram de dispensa de segundo grau de consanguinidade."]
        y["curiosidades"] = ["Os avós paternos e maternos dela e dele eram os mesmos: Quintal e Nóbrega, da Calheta."]
        x["factos"] = [{"tipo": "casamento", "data": f"{a - 1}-06-10", "fonte": "Ponta do Sol, Casamentos 1840-1849, imagem 77 (exemplo inventado)",
                        "nivel": "imagem", "grupo": "assento-casamento-x-y", "texto": "Dispensa de segundo grau de consanguinidade (exemplo inventado)."}]
        w1["_fim"] = w2["_fim"] = True
        return
    pai = nova("M", a - R.randint(27, 38), ger + 1, lado)
    mae = nova("F", a - R.randint(24, 33), ger + 1, lado)
    filho["pai"], filho["mae"] = pai["id"], mae["id"]
    filho["certeza_pai"], filho["certeza_mae"] = certeza(ger), certeza(ger)
    ano_c = a - R.randint(1, 3)
    loc = R.choice([filho["nascimento"]["local"], mae["nascimento"]["local"]])
    pai["casamento"] = [{"data": f"{ano_c}-{R.randint(1, 12):02d}-{R.randint(1, 28):02d}", "conjuge": mae["id"], "local": loc}]
    ligar(pai, ger + 1, lado)
    ligar(mae, ger + 1, lado)


def decorar(p):
    """Factos e curiosidades inventados, mas coerentes com as datas."""
    a = int(p["nascimento"]["data"][:4])
    if "factos" not in p:
        p["factos"] = [{"tipo": "batismo" if a < 1911 else "nascimento", "data": p["nascimento"]["data"],
                        "fonte": fonte(p, "batismo"), "nivel": "imagem" if a > 1700 else "indice", "grupo": "assento-" + p["id"],
                        "texto": f"Nasceu em {p['nascimento']['local']} (exemplo inventado)."}]
    if "prob" in (p.get("certeza_pai"), p.get("certeza_mae")):
        # uma ligação «provável» pede duas provas independentes: aqui, o batismo e um casamento de um irmão (inventados)
        p["factos"].append({"tipo": "outro", "data": f"{a + R.randint(20, 30)}-01-15", "fonte": fonte(p, "casamento"), "nivel": "imagem",
                            "grupo": "casamento-irmao-" + p["id"], "texto": "Um irmão casa e o assento nomeia os mesmos pais (exemplo inventado)."})
    c = p.setdefault("curiosidades", [])
    if p["sexo"] == "M" and 1876 <= a <= 1898 and R.random() < 0.4:
        c.append("Mobilizado para a Grande Guerra; aparece num boletim individual do exército.")
    if p["sexo"] == "M" and 1850 <= a <= 1885 and R.random() < 0.25:
        c.append("Tirou passaporte para o Brasil; voltou anos depois.")
    if p["sexo"] == "M" and 1855 <= a <= 1892 and R.random() < 0.15:
        c.append("Partiu para o Havai num navio de 1884, com a mulher e os filhos pequenos.")
    if 1700 <= a <= 1840 and R.random() < 0.18:
        c.append("Assina o nome no assento de casamento, quando quase todos fazem uma cruz.")
    if "obito" in p and R.random() < 0.12 and a < 1900:
        c.append("O óbito diz que morreu «de repente, sem sacramentos».")
    if not c:
        p.pop("curiosidades")


def main(saida):
    # raiz: a pessoa de partida, nascida em 1999
    raiz = nova("F", 1999, 0, None, apelido="Teixeira Camacho", local="Funchal")
    raiz["id"] = "ines1999"
    raiz["nome"] = "Inês Teixeira Camacho"
    raiz["oficio"] = ""
    pai = nova("M", 1969, 1, "p")
    mae = nova("F", 1972, 1, "m")
    raiz["pai"], raiz["mae"] = pai["id"], mae["id"]
    raiz["certeza_pai"] = raiz["certeza_mae"] = "orig"
    pai["casamento"] = [{"data": "1996-08-17", "conjuge": mae["id"], "local": "Estreito de Câmara de Lobos"}]
    ligar(pai, 1, "p")
    ligar(mae, 1, "m")
    for p in pessoas:
        decorar(p)
    # um segundo casamento e uma criança que morreu cedo, como se vê nos livros
    for p in pessoas:
        if p["_ger"] == 3 and p["sexo"] == "M" and "obito" in p and R.random() < 0.5 and "notas" not in p:
            p["notas"] = "EXEMPLO: viúvo, casou segunda vez. Um filho do primeiro casamento morreu aos 2 anos (o nome passou ao irmão seguinte)."
    for p in pessoas:
        p.pop("_ger", None)
        p.pop("_lado", None)
        p.pop("_fim", None)
    with open(saida, "w", encoding="utf-8") as f:
        json.dump(pessoas, f, ensure_ascii=False, indent=1)
    print(f"{len(pessoas)} pessoas inventadas escritas em {saida}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "familia-inventada.json")
