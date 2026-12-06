---
name: genealogia-portugal
description: >-
  Investigação genealógica em registos portugueses (continente, Madeira e Açores) com método de prova — encontrar e ler assentos paroquiais e de registo civil, montar e verificar a árvore, e saber quando o online acaba. Usa esta skill sempre que alguém quiser descobrir antepassados portugueses, ler um batismo, casamento ou óbito antigo, pesquisar no FamilySearch, tombo.pt, DigitArq, ABM ou arquivos dos Açores, desfazer homónimos, preparar uma ida à sala de leitura de um arquivo, ou organizar uma árvore em GEDCOM — mesmo que não diga "genealogia" (ex.: "quem era o meu tetravô?", "de que freguesia vinha a família?", "procuro o assento do meu bisavô para a cidadania").
---

# Genealogia em registos portugueses

Esta skill transforma o Claude num parceiro de investigação genealógica especializado em Portugal. Nasceu de um caso real: várias semanas a reconstituir uma árvore madeirense com mais de 800 pessoas, até ao século XVI, quase só com registos online e transcrição automática. O que está aqui é o método que resultou e, sobretudo, os erros que custaram caro.

O objetivo não é "encontrar nomes". É chegar a uma árvore em que cada ligação diz **de onde vem** e **com que grau de certeza**, e em que nada inventado passa por facto.

## Princípios (lê isto antes de começar)

1. **A ausência de resultados não prova nada.** Uma pesquisa pode dar zero por causa do OCR, dos acentos, de uma abreviatura, de uma grafia antiga, de um título de catálogo errado ou de um livro arquivado noutro sítio. No caso que deu origem a esta skill, "este livro não existe" foi dito pelo menos seis vezes — e as seis estavam erradas. Antes de concluir que algo não existe, lê `references/familysearch-texto-completo.md` (secção "Porque é que deu zero").
2. **Nunca ligues duas pessoas só pelo nome.** Em freguesias pequenas, meia dúzia de nomes repete-se durante séculos. Uma coincidência de nome não prova nada, nem a favor nem contra. Liga pessoas por um documento que diga a relação (filiação, avós, padrinhos que batem, sítio de residência, cônjuge).
3. **Cada ligação tem um grau de certeza** — provada (assento lido), provável (dedução forte, falta o assento), em dúvida (leitura incerta ou contradição). Diz sempre qual é. Uma hipótese tua é uma hipótese, mesmo que pareça óbvia.
4. **Uma abreviatura expandida é um palpite.** «Fr.a» pode ser Ferreira, Fernandes ou Francisca. Só vale a leitura por extenso noutro assento.
5. **Árvores colaborativas e genealogias publicadas são pistas, não provas.** Confirma com o assento. Já aconteceu um documento primário corrigir uma genealogia impressa.
6. **Antes de mudar uma ligação, procura nas notas.** O que parece um erro pode já ter sido resolvido por outro assento.
7. **Pessoas vivas não se publicam.** Ver `references/privacidade-e-etica.md`.

## Fluxo de trabalho

### 1. Começar pelos vivos
Pede o que a pessoa já sabe: nomes completos, datas e freguesias de pais, avós e bisavós; alcunhas; quem emigrou e para onde. Sugere que fale com os mais velhos da família **agora** — a memória oral é o que nenhum arquivo tem para o século XX, e desaparece com quem a guarda. Há um guião de perguntas em `templates/guiao-entrevista-familia.md`.

### 2. Registo civil (séc. XX até 1911)
O registo civil é obrigatório em Portugal desde **1911**. Para esse período, as certidões completas (nascimento, casamento, óbito) dão pais, avós e idades. Antes de 1911, os livros paroquiais.

### 3. Encontrar o livro certo
Descobre onde estão os livros da freguesia: lê `references/arquivos-por-regiao.md`. Em resumo: o tombo.pt diz onde está cada livro; os arquivos distritais (DigitArq), a Torre do Tombo, o arquivo da Madeira e os dos Açores têm as imagens; o FamilySearch tem muitas das mesmas imagens e, para várias regiões, **transcrição automática pesquisável**.

### 4. Pesquisar e ler
- Se houver texto completo no FamilySearch, é o motor mais rápido: `references/familysearch-texto-completo.md`.
- Se não houver, folheia por imagem, estimando imagens por ano.
- Para ler cada tipo de assento (o que dá, fórmulas, abreviaturas, vocabulário): `references/ler-assentos.md`.
- **Casamento primeiro, batismos depois**: o casamento dá a freguesia e a janela dos batismos dos filhos.
- Descobre cedo **que livros nomeiam os quatro avós** naquela freguesia e época: cada assento desses vale três gerações.

### 5. Verificar antes de ligar
Antes de acrescentar uma pessoa ou ligação, passa pelas armadilhas em `references/armadilhas.md` (homónimos, crianças que morrem e cujo nome é reutilizado, apelidos que mudam, alcunhas, leituras que não existem no corpus). Regista o grau de certeza e a fonte (livro, imagem, data do assento).

### 6. Organizar
Mantém uma fonte de dados única e notas por sessão. Formato, GEDCOM e auditoria: `references/provas-e-organizacao.md`. Há scripts:
- `scripts/auditoria_arvore.py arvore.json` — procura erros de cronologia, referências partidas, idades implausíveis e possíveis duplicados.
- `scripts/json_para_gedcom.py arvore.json arvore.ged` — exporta para GEDCOM (MyHeritage, FamilySearch, Ancestry), com o grau de certeza e as fontes em nota.

### 7. Quando o online acaba
Por volta de 1600–1650 (varia) faltam livros, e há linhas que fecham (expostos, filhos de pais incógnitos). O que ainda se pode fazer — sala de leitura, dispensas matrimoniais, testamentos, róis de confessados, fontes fiscais, ADN — está em `references/quando-o-online-acaba.md`.

## Como responder à pessoa

- Diz o que encontraste, **com a citação do assento** (livro, imagem ou folha, data) e o grau de certeza.
- Separa claramente o que está provado do que é hipótese.
- Quando uma pesquisa falha, diz o que tentaste e o que ainda pode explicar a falha — não digas que "não existe".
- Mostra o pormenor humano quando aparece (ofícios, testamentos, alcunhas, quem não pôde pagar o enterro): é isso que torna a história da família viva, e é frequentemente o que a pessoa mais valoriza.
- No fim de cada sessão de trabalho, deixa uma nota: o que se achou, os becos fechados (para não repetir) e os próximos alvos. Modelo em `templates/nota-de-sessao.md`.

## Ficheiros desta skill

| Ficheiro | Quando ler |
|---|---|
| `references/arquivos-por-regiao.md` | Para saber onde estão os livros de uma freguesia |
| `references/familysearch-texto-completo.md` | Antes de pesquisar no FamilySearch; quando uma pesquisa dá zero |
| `references/ler-assentos.md` | Para ler e interpretar um assento |
| `references/armadilhas.md` | Antes de ligar duas pessoas |
| `references/provas-e-organizacao.md` | Para montar a árvore, o GEDCOM e as notas |
| `references/quando-o-online-acaba.md` | Quando a pesquisa online esgota |
| `references/privacidade-e-etica.md` | Antes de publicar ou partilhar qualquer coisa |
| `templates/` | Entrevista à família, nota de sessão, lista para a sala de leitura, ficha de pessoa |
