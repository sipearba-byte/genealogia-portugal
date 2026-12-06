# Provas e organização da árvore

## Graus de certeza

| Código | Nome | Quando usar |
|---|---|---|
| `prov` | Provada | O assento (ou um índice fiável) foi lido e diz a relação |
| `prob` | Provável | Dedução forte (vários indícios que batem), mas falta o assento direto |
| `duv` | Em dúvida | Leitura incerta, contradição entre fontes, ou só uma pista |

Regista o grau **por ligação** (pessoa → pai, pessoa → mãe), não só por pessoa. Uma pessoa pode estar provada e o pai dela só provável.

Cada facto leva a fonte: livro (título como está no catálogo), imagem ou folha, data do assento, e de preferência o identificador da imagem (FamilySearch) ou a cota (arquivo).

## Uma fonte de dados

Mantém a árvore num ficheiro JSON — uma pessoa por entrada — e gera tudo o resto a partir dele (GEDCOM, gráficos, a história). Assim nada se contradiz entre versões. Modelo em `templates/pessoa.json` e exemplo completo em `exemplo/arvore-exemplo.json` (repositório).

Campos usados pelos scripts:

```json
{
  "id": "jose1781",
  "nome": "José Exemplo",
  "sexo": "M",
  "nascimento": {"data": "1781-03-02", "local": "Freguesia X", "tipo": "batismo"},
  "casamento": [{"data": "1805-06-10", "conjuge": "maria1784", "local": "Freguesia X"}],
  "obito": {"data": "1840-11-03", "local": "Freguesia X"},
  "pai": "manuel1750",
  "mae": "ana1755",
  "certeza_pai": "prov",
  "certeza_mae": "prov",
  "oficio": "lavrador",
  "sitio": "Lombo do Exemplo",
  "factos": [
    {"tipo": "batismo", "data": "1781-03-02",
     "fonte": "Freguesia X, Batismos 1770-1790, imagem 45",
     "texto": "baptizei a José, filho legítimo de…"}
  ],
  "notas": "Há outro José, filho do mesmo casal, n. 1779, que morreu em criança."
}
```

Datas incompletas são aceites: `"1781"`, `"1781-03"`, ou `"c. 1781"` (aproximada).

## Scripts

- `python scripts/auditoria_arvore.py arvore.json` — verifica:
  - referências partidas (pai/mãe/cônjuge que não existem no ficheiro);
  - cronologia impossível (óbito antes do nascimento, casamento antes do nascimento, filho nascido depois da morte da mãe ou mais de um ano depois da do pai);
  - idades implausíveis (pai com menos de 14 ou mais de 75 anos ao nascimento do filho; mãe com menos de 13 ou mais de 52; casamento antes dos 12);
  - gerações em falta (filho que casa mais de 60 anos depois dos pais);
  - possíveis duplicados (mesmo nome, datas compatíveis e os mesmos pais ou sem pais);
  - quem entra mais de uma vez como antepassado (colapso de árvore) — informativo.
- `python scripts/json_para_gedcom.py arvore.json arvore.ged` — exporta GEDCOM 5.5.1, com o grau de certeza e as fontes em `NOTE` e `SOUR`, pronto para MyHeritage, FamilySearch ou Ancestry.

Corre a auditoria depois de cada sessão grande. Ela apanha o que a pesquisa documento a documento não vê (uma pessoa ligada como filha do próprio irmão, por exemplo).

## Notas de sessão

No fim de cada sessão, escreve uma nota (modelo em `templates/nota-de-sessao.md`) com:
- o que se achou, com as citações;
- **os becos fechados** — o que se procurou e não estava, e onde — para nunca repetir;
- mapas imagem → data dos livros abertos;
- os próximos alvos, por ordem.

E mantém um **documento-mestre** (o estado da árvore em números, o que está provado, as questões em aberto, onde está cada ficheiro), revisto com data.

## História em prosa

A árvore não é para ler. Escreve à parte a história da família por temas (origens dos apelidos, ofícios, emigração, testamentos, os que não sabiam escrever e os que sabiam), sempre com a distinção entre provado e hipótese. É a parte que a família lê.
