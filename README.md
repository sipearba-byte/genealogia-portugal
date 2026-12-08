# genealogia-portuguesa

Uma skill para o Claude (e outros agentes de IA) que ajuda a pesquisar antepassados em registos portugueses: continente, Madeira e Açores.

*English version: [README.en.md](README.en.md)*

## Porque fiz isto

Comecei a reconstruir a árvore da minha família, que é madeirense, e percebi que o difícil não é encontrar o livro paroquial. É lê-lo (letra dos séculos XVI a XIX, abreviaturas, transcrições automáticas com erros) e não ligar a pessoa errada (homónimos, apelidos que mudam, o irmão que herda o nome de quem morreu criança).

Ao fim de várias semanas, com a ajuda do Claude, a árvore já tinha mais de 700 pessoas, algumas até ao século XVI. Esta skill junta o método que funcionou e os erros que me custaram mais tempo, para quem vier a seguir não os repetir.

## O que faz

- Diz onde estão os livros de cada freguesia (tombo.pt, DigitArq, ABM na Madeira, Açores, FamilySearch) e por onde começar em cada distrito.
- Ensina a usar a pesquisa de texto completo do FamilySearch: filtros de lugar, fórmulas por época, pesquisas de controlo, e porque é que uma pesquisa dá zero sem querer dizer que o assento não existe.
- Propõe um protocolo para ler assentos com IA: transcrição fiel, segunda leitura cega por outro modelo, revisão de nomes e datas.
- Cada ligação tem um grau de prova (visto no original, só em índice, provável, hipótese, em dúvida, refutado), e três cópias do mesmo assento contam uma vez.
- Tem uma lista de armadilhas reais e um guia para quando o online acaba (sala de leitura, dispensas, testamentos, inventários).
- Tem um guia da Madeira entre 1500 e 1700 e um guia de ADN para famílias endogâmicas.
- Inclui scripts em Python, sem dependências: auditoria da árvore, exportação para GEDCOM e uma árvore interativa em HTML, que mostra os antepassados de cima para baixo (tu no topo, depois os pais, os avós…), com clique em cada pessoa para ver os detalhes.
- Ajuda a contar o que se descobriu: curiosidades, progresso por geração e a história da família em capítulos.

## Instalar

- **Claude Code (plugin):** `/plugin marketplace add sipearba-byte/genealogia-portuguesa` e depois `/plugin install genealogia-portuguesa@genealogia-portuguesa`. Para atualizar: `/plugin marketplace update`.
- **Outros agentes:** `npx skills add sipearba-byte/genealogia-portuguesa`.
- **App do Claude:** descarrega o ficheiro `genealogia-portuguesa.skill` e adiciona-o como skill, se a tua conta permitir.
- **À mão:** copia a pasta `genealogia-portuguesa/` para a pasta de skills do teu agente.

## Usar

Fala normalmente. Alguns exemplos:
- «O meu bisavô nasceu em 1902 numa freguesia de Viseu. Por onde começo?»
- «Tenho este batismo de 1748. Ajuda-me a ler e a perceber quem são os avós.»
- «Pesquisei o casamento dos meus tetravós no FamilySearch e deu zero. Quer dizer que não existe?»
- «Vou à sala de leitura na sexta. Prepara-me a lista.»

Guarda os dados da tua família numa pasta tua, fora deste repositório.

## Exemplo

Para veres o que esperar no fim da pesquisa (ou a meio dela), há uma **família inventada** de 254 antepassados em 9 gerações, gerada à mão para este repositório. Não é ninguém real.

- Abre [`exemplo/familia-inventada.html`](exemplo/familia-inventada.html) no browser (ficheiro único, funciona offline). Começa com a pessoa, os pais e os avós; carrega em «+» para abrir mais, ou escolhe «Só o lado da mãe» para ver um ramo de cada vez.
- Cada pessoa tem ficha com datas, onde viveu, ofício, fontes e o grau de certeza da prova.
- O que a árvore mostra: antepassados repetidos (famílias que se cruzam), linhas que páram e porquê.

![Árvore a abrir](exemplo/img/1-abre-com-pais-e-avos.png)
![Só um ramo](exemplo/img/3-so-um-ramo.png)

A tua árvore fica numa pasta tua, fora deste repositório: `python3 genealogia-portuguesa/scripts/gerar_arvore_html.py arvore.json arvore.html --raiz <id>`.

## Scripts

```bash
python genealogia-portuguesa/scripts/auditoria_arvore.py a-minha-arvore.json
python genealogia-portuguesa/scripts/json_para_gedcom.py a-minha-arvore.json arvore.ged
python genealogia-portuguesa/scripts/gerar_arvore_html.py a-minha-arvore.json arvore.html --raiz <id>
```

Por defeito, o GEDCOM e a página omitem as pessoas que possam estar vivas (`--incluir-vivos` desliga isto, para uso privado). O formato do JSON está em `genealogia-portuguesa/references/provas-e-organizacao.md`. Para experimentar, usa a família inventada em `exemplo/` (tem erros de propósito para a auditoria apanhar).

## Como foi feita e o que ainda falta

Escrevi-a com a ajuda do Claude, da Anthropic, a partir de um caso real, e testei-a com 16 casos em português (há mais dois, sobre a forma como a conversa abre e sobre as fontes para conhecer cada pessoa, ainda por correr). As respostas das outras skills e dos modelos sem a skill também foram comparadas. Algumas partes não estão verificadas (os prazos legais de acesso aos registos, as regras de muitos arquivos); isso está assinalado nos ficheiros. Se encontrares um erro, abre uma *issue*.

Já existem boas skills de genealogia, por exemplo [sliday/genealogy-research](https://github.com/sliday/genealogy-research), a [receita portuguesa da Kinprove](https://github.com/Kinprove/genealogy-research-recipes) e a [isaac-familysearch](https://github.com/desouzawizard/isaac-familysearch). Esta não pretende substituí-las: o foco é a leitura de assentos portugueses, a Madeira e os Açores em profundidade, e a entrega à família.

## Privacidade e ética

Não publiques pessoas vivas. Não republiques em massa imagens de arquivos ou do FamilySearch, e respeita os termos de cada site (não automatizes a recolha). Os registos mostram expostos, filhos naturais, escravatura e pobreza: trata isso com cuidado. Isto não é aconselhamento jurídico; para um pedido de cidadania só contam as certidões oficiais.

## Contribuir

Ver [CONTRIBUTING.md](CONTRIBUTING.md). Em resumo: uma lição só entra quando se confirma em mais de um caso, e nunca com nomes de famílias reais.

## Licença

MIT.

## Que plano e que modelo usar

*Os modelos mudam depressa. Esta recomendação é por escalão e vale para a data indicada.*

- Para o Claude pesquisar no browser (Claude in Chrome) é preciso um plano pago; o Pro chega. Confirma em claude.com/pricing.
- **Modelo médio (Sonnet) mais recente** para o dia a dia: pesquisar, montar e organizar a árvore.
- **Modelo mais forte (Opus)** só para o difícil: letra antiga, contradições, homónimos, uma ligação importante.
- **Modelo pequeno (Haiku)** não é aconselhado para montar a árvore.
- Para os créditos renderem: uma freguesia ou uma pergunta por conversa, a árvore e as notas em ficheiro, conversa nova a seguir, e imagens só das páginas certas.

Testado em 8 de dezembro de 2026 com Sonnet 5.5, Opus 5.5 e Haiku 5.5. Quando sair um modelo novo, corre os casos da pasta `evals/` antes de mudar a recomendação.
