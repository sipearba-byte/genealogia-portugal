# Provas e organização da árvore

## Índice
1. O padrão de prova (GPS) em cinco linhas
2. Analisar cada fonte: original, derivada, autoral
3. Graus de certeza (por ligação)
4. Grupos de independência
5. Argumento de prova
6. Uma fonte de dados (JSON)
7. Scripts
8. Notas de sessão e registo de pesquisas
9. História em prosa e árvore interativa

## 1. O padrão de prova (GPS) em cinco linhas

O *Genealogical Proof Standard* é a referência usada pelos genealogistas profissionais. Uma conclusão só está "provada" quando:
1. a pesquisa foi **razoavelmente exaustiva** (procuraste em todas as fontes que podiam ter a resposta, não só na primeira que deu resultado);
2. cada facto tem **citação completa**;
3. as provas foram **analisadas e correlacionadas** (não só somadas);
4. as **contradições foram resolvidas** (não ignoradas);
5. a conclusão está **escrita e fundamentada**.

O ponto 1 é o que mais falha com IA: uma ferramenta encontra uma coisa e pára. Por isso existe o registo de pesquisas (secção 8).

## 2. Analisar cada fonte

Três perguntas para cada facto (método de Elizabeth Shown Mills, *Evidence Explained*):

| Pergunta | Respostas | No caso português |
|---|---|---|
| A **fonte** é… | original / derivada / autoral | A **imagem** do livro paroquial é original. O **índice** do FamilySearch ou do MyHeritage, uma transcrição automática ou uma árvore colaborativa são **derivados**. Uma genealogia publicada é **autoral**. |
| A **informação** é… | primária / secundária / indeterminada | Num batismo, a data do batismo é primária (o pároco estava lá); a naturalidade dos avós é secundária. Num óbito, a **idade é quase sempre secundária e arredondada**. |
| A **evidência** é… | direta / indireta / negativa | "Filho de X e Y" é direta. Uma madrinha com o nome da avó é indireta. **Negativa** é uma conclusão tirada da ausência de algo que *devia* estar lá (ex.: o filho não aparece nos batismos de 10 anos de um livro completo e bem transcrito). Não é o mesmo que "não encontrei". |

## 3. Graus de certeza (por ligação)

Regista o grau **por ligação** (pessoa → pai, pessoa → mãe), não só por pessoa.

| Código | Nome | Quando usar |
|---|---|---|
| `orig` | Provada no original | O assento foi **visto na imagem** (ou no livro) e diz a relação; a leitura foi confirmada |
| `indice` | Só em índice ou transcrição | A relação vem de um índice, de uma transcrição automática ou de um extrato, e a imagem ainda não foi vista |
| `prob` | Provável | Vários indícios **independentes** batem (ver secção 4), mas falta o assento direto |
| `hip` | Hipótese | Uma ideia a testar (um apelido, uma coincidência de sítio e época). Nunca entra na história como facto |
| `duv` | Em dúvida | Leitura incerta, ou contradição entre fontes por resolver |
| `refut` | Refutada | Foi testada e está errada. **Não apagues**: deixa registado porquê, para ninguém a voltar a ligar |

O código antigo `prov` (v0.1) é aceite e lido como `orig`; a auditoria pede que o substituas.

Duas regras que evitam graus inflacionados:
- **Só índice ou transcrição, mesmo repetido em vários sítios, é `indice`, nunca `prob`.**
- **Datas que se contradizem** (por exemplo, a mãe morre antes de o filho nascer) **dão `duv`**; `refut` só depois de a contradição ser verificada na imagem.

Regra prática: só `orig` e `prob` podem aparecer como "facto" na história da família, e o `prob` sempre com a palavra "provavelmente".

## 4. Grupos de independência

Três cópias do mesmo assento não são três provas. O índice do FamilySearch, o índice do MyHeritage e a árvore de um primo que copiou esse índice contam **uma vez**.

Em cada facto, regista `grupo` = o assento ou documento de onde tudo vem (ex.: `"Bat. 1748, Freguesia X, livro 1746-1771, img. 38"`). Para chegar a `prob`, precisas de pelo menos **dois grupos diferentes** (ex.: um batismo com avós + um casamento de um irmão com os mesmos avós).

## 5. Argumento de prova

Quando uma ligação é difícil (homónimos, contradições, evidência indireta), escreve um argumento curto na nota da pessoa:

```
Pergunta: Quem eram os pais de [pessoa] (n. c. 1720)?
Conclusão: [pai] × [mãe] — grau: prob
Provas (grupos independentes):
  1. [assento, cota] — diz …
  2. [assento, cota] — diz …
Contradições e como se resolveram:
  - [assento] dá outra mãe → [porquê se descarta: cópia borrada / homónimo / segundo casamento]
Pesquisas sem resultado que importam (evidência negativa):
  - [livro, anos, variantes] — não há outro [nome] filho de [casal] nessa janela
O que mudaria a conclusão: [documento concreto]
```

## 6. Uma fonte de dados (JSON)

Mantém a árvore num ficheiro JSON — uma pessoa por entrada — e gera tudo o resto a partir dele (GEDCOM, árvore interativa, a história). Modelo em `templates/pessoa.json`; exemplo completo em `exemplo/arvore-exemplo.json` (na raiz do repositório, fora da pasta da skill).

```json
{
  "id": "jose1781",
  "nome": "José Exemplo",
  "sexo": "M",
  "nascimento": {"data": "1781-03-02", "local": "Freguesia X", "tipo": "batismo"},
  "casamento": [{"data": "1805-06-10", "conjuge": "maria1784", "local": "Freguesia X"}],
  "obito": {"data": "1840-11-03", "local": "Freguesia X"},
  "pai": "manuel1750", "mae": "ana1755",
  "certeza_pai": "orig", "certeza_mae": "orig",
  "oficio": "lavrador", "sitio": "Lombo do Exemplo",
  "factos": [
    {"tipo": "batismo", "data": "1781-03-02",
     "fonte": "Freguesia X, Batismos 1770-1790, imagem 45",
     "nivel": "imagem",
     "grupo": "Bat. 1781 José, Freguesia X",
     "texto": "baptizei a José, filho legítimo de…"}
  ],
  "curiosidades": ["Assinou o casamento pelo próprio punho"],
  "notas": "Há outro José, filho do mesmo casal, n. 1779, que morreu em criança."
}
```

- `nivel` de cada facto: `imagem` (visto no original), `indice`, `transcricao` (automática), `arvore` (colaborativa), `publicado` (genealogia impressa), `oral` (memória da família).
- Datas incompletas são aceites: `"1781"`, `"1781-03"`, `"c. 1781"`.
- `curiosidades`: frases curtas e verdadeiras que aparecem nos cartões da árvore interativa (ofício, se sabia escrever, alcunha, testamento, emigração).

## 7. Scripts

- `python scripts/auditoria_arvore.py arvore.json` — verifica referências partidas; cronologia impossível; idades implausíveis; gerações em falta; possíveis duplicados (incluindo o irmão que morreu em criança); ligações `orig` sem nenhum facto com `nivel: imagem`; ligações `prob` com um só grupo de independência; códigos antigos (`prov`); e mostra o colapso de árvore.
- `python scripts/json_para_gedcom.py arvore.json arvore.ged [--incluir-vivos]` — exporta GEDCOM 5.5.1 com grau de certeza e fontes em nota; por defeito omite quem pode estar vivo (na dúvida, trata como vivo).
- `python scripts/gerar_arvore_html.py arvore.json arvore.html --raiz <id> [--incluir-vivos]` — gera a árvore interativa (ver secção 9).

Corre a auditoria depois de cada sessão grande.

## 8. Notas de sessão e registo de pesquisas

- **Registo de pesquisas** (`templates/registo-de-pesquisas.md`): uma linha por pesquisa — fonte, anos/folhas, termos e variantes, resultado, e **o motivo provável de um zero**. É o que permite dizer "razoavelmente exaustiva" e o que impede repetir becos.
- **Nota de sessão** (`templates/nota-de-sessao.md`): achados com citação e grau, becos fechados, mapas imagem → data, próximos alvos.
- **Documento-mestre**: estado da árvore em números, o que está provado, questões em aberto, onde está cada ficheiro — revisto com data.
- **Antes de anunciar um achado, confronta com o dossiê.** Já aconteceu apresentar como "novo" algo que estava registado.

## 9. História em prosa e árvore interativa (a entrega final)

Uma família não é uma lista de nomes. No fim, entrega duas coisas:
1. **A árvore interativa** (`scripts/gerar_arvore_html.py`): uma página que abre no telemóvel ou no computador, sem internet. Mostra a árvore de cima para baixo: a pessoa de partida no topo, os pais por baixo, depois os avós, e assim até onde o registo chega, com a geração escrita em cada linha (pais, avós, bisavós…). Carregar numa pessoa abre um painel com datas, lugares, ofício, curiosidades, grau de certeza e fontes; ao abrir só se veem pais e avós, as gerações mais distantes abrem-se com um «+», e dá para ver só um ramo («Só o lado do pai/da mãe», «Ver só este ramo»), com o número de antepassados de cada lado. Há também uma «Ficha» para navegar pai a pai.
2. **A história da família** em capítulos (guia em `templates/historia-da-familia.md`): origens dos apelidos, onde viviam, ofícios, emigração, testamentos, as vidas difíceis. Sempre com a distinção entre provado e hipótese.

Antes de partilhar qualquer uma: confirma que a proteção de vivos está ligada (é o padrão), e ver `privacidade-e-etica.md`.

## Acrescentado na versão 0.2.1

### Auditorias que valem a pena
- **Auditoria de coerência** (`scripts/auditoria_arvore.py`): datas impossíveis, intervalos de geração > 60–70 anos, filho casado antes de nascer, duplicados, ids repetidos. Corre-a sempre que a árvore crescer muito: apanha o que a leitura documento a documento não vê (no caso real, um salto de 73 anos entre pai e filho). Quando um elo falha, baixa o grau e anota; não apagues.
- **Auditoria das dispensas**: para cada casamento entre parentes calcula, a partir da árvore, o grau canónico e compara com o grau escrito no assento; faz também o teste negativo para casamentos até 1917 (sem dispensa não pode haver antepassado comum até ao 4.º grau; o limite do impedimento antes do Código de 1917 não está verificado). É um teste independente da árvore: três acertos exatos valem mais do que mil nomes concordantes. Se o resultado depende de um elo em dúvida, diz-o.
- **Antes de exportar o GEDCOM**: ids únicos (ids repetidos fazem os sites fundir pessoas) e os nomes compostos separados do apelido, com lugares completos.
- **Backups numerados** da árvore no fim de cada livro ou bloco de trabalho, com contagens por grau de prova e por geração.

### Registar o que não resultou
- Regista os negativos com detalhe (livro, imagens, nomes procurados) e diz se foram firmes (imagens legíveis) ou não firmes (tinta, margens, OCR). «Procurado, nada achado» numa fonte não é ausência de rasto.
- No fim de cada bloco escreve um balanço: livros varridos, rendimento, contagens, verificações pendentes, o que só se resolve com imagens sem índice, presença no arquivo, custo ou ADN.
- **Não escrevas horas ou durações sem consultar o relógio**; relatórios de tempo estimados de cabeça saem sistematicamente errados.
- Um colapso de linhagem (o mesmo casal por dois caminhos) marca-se, não se duplica.

### Estados de conclusão (por pergunta, não por facto)
Além do grau de cada ligação, dá um estado à **conclusão** de cada pergunta importante: `provado` (vários grupos de independência, pelo menos um original lido, conflitos explicados), `provável` (pelo menos dois grupos de independência, sem conflito aberto; um só grupo fica `possível`), `possível` (coerente, mas só por nome, idade ou lugar), `por resolver` (falta uma fonte concreta) e `refutado` (um documento diz o contrário; regista-o). Usa `templates/argumento-de-prova.md`. Quando o estado for `possível` ou inferior, não escrevas a ligação como facto nas histórias para a família.
