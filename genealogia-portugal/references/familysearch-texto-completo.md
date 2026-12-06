# FamilySearch: pesquisa de texto completo

*Verificado em dezembro de 2026.*

O FamilySearch transcreveu automaticamente (com IA) milhões de imagens de livros paroquiais que **não têm índice**. A pesquisa de texto completo procura palavras dentro dessas transcrições e devolve o assento com o texto. Para regiões com boa cobertura (a Madeira, por exemplo, desde o século XVI em vários livros), é o motor mais rápido que existe.

Exige conta gratuita no FamilySearch.

## Índice
1. Como montar a pesquisa
2. Levantar o catálogo com fórmulas
3. Navegar um livro pela transcrição
4. Índices alfabéticos transcritos
5. Porque é que deu zero
6. Limites conhecidos

## 1. Como montar a pesquisa

- Usa **sempre o filtro de lugar** (país → região → concelho; nos Açores há mais um nível, a ilha). Sem filtro, os resultados afogam-se no Brasil.
- Filtrar só pela região varre a região inteira; filtrar pelo concelho tira ruído.
- Frases de **2 a 4 palavras entre aspas** funcionam melhor. Frases longas dão zero (a transcrição nunca é exatamente igual ao que esperas); palavras soltas dão dezenas de milhares.
- **Duas frases entre aspas funcionam como OU**, não como E.
- **Os acentos contam**: «Quitéria» e «Quiteria» dão resultados diferentes. Pesquisa as duas formas.
- Usa a **grafia antiga**: «Joze», «Manoel», «Anna», «Roza», «Ignacia», «Izabel», «Glz» (Gonçalves).
- Junta o **sítio** (lugar dentro da freguesia) para filtrar.
- **Usa a invocação da igreja como filtro de freguesia**: o nome completo da paróquia («Graça do Estreito», «Senhora da Conceição de…») aparece em quase todos os assentos e separa a tua freguesia de homónimas noutras terras e no Brasil.
- **Pesquisa por frases que o pároco escrevia**, não só por nomes: «sua mulher Maria Roza», «viuvo que ficou de…», «filho de Manoel» — devolvem poucos assentos e certeiros.
- **Nomes raros de mulheres** são a melhor chave: os homens repetem-se às dezenas, as mulheres têm nomes mais distintivos e aparecem como madrinhas, o que as liga a outras famílias.
- Não reconstruas frases de memória: parte de um resultado real e navega a partir dele.
- Do resultado tira o identificador da imagem e abre a vista de transcrição; confirma sempre no texto (e, se possível, na imagem) antes de aceitar.

O formato do URL de pesquisa muda com o tempo. Monta a pesquisa na interface (separador "Texto completo"), aplica os filtros de lugar à esquerda e depois reutiliza o URL, trocando só a frase.

## 2. Levantar o catálogo com fórmulas

Para saber **que livros existem** em texto completo numa terra, não procures nomes de família (um nome que não exista nessa freguesia devolve zero e parece dizer que o livro não existe). Procura as palavras que todos os párocos escreviam:

| Tipo de livro | Fórmula | Época que tende a abrir |
|---|---|---|
| Batismos do séc. XVI | «Baptizei Eu» (pronome depois do verbo) | 1530–1620 |
| Batismos (geral) | «baptizei» | sobretudo XVIII–XIX |
| Casamentos do séc. XVII | «recebi in facie» (de *in facie Ecclesiae*) | 1600–1700 |
| Casamentos do séc. XIX | «em matrimonio», «receberam», «matrimonialmente» | XIX |
| Óbitos antigos | «falleceo» | XVII–XVIII |
| Óbitos | «falleceu» | XIX |
| Assentos com avós | «netto paterno», «neto paterno», «pella parte paterna», «neta materna» | variável |

- **As fórmulas são datadas**: as do séc. XVII dão zero em livros do séc. XVI. Faz o levantamento por época, não só por tipo.
- Olha para algumas páginas de resultados, a ritmo humano, e anota **a lista de livros únicos** (título + filme), não os assentos.
- **Concelho pequeno → fórmula. Cidade → apelido raro.** Numa cidade, a fórmula devolve milhares de páginas.
- Outra forma rápida: pesquisa um **nome muito comum** da freguesia e olha só para a lista de livros que aparece nos resultados. Normalmente há muito mais transcrito do que parece — e isso muda o plano.
- Mantém um ficheiro com o catálogo descoberto: ele cresce à medida que as pesquisas revelam livros novos.

## 3. Navegar um livro pela transcrição

- Na vista de transcrição, a caixa "Imagem N de [total]" aceita um número e salta.
- Estima imagens por ano (ex.: 173 imagens para 15 anos ≈ 11 por ano) e salta para perto da data.
- Cada salto devolve o texto das páginas; dá para ler um livro pela transcrição, uma imagem de cada vez, sem olhar para o manuscrito.
- Guarda "mapas" imagem → data de cada livro, para não repetir.

## 4. Índices alfabéticos transcritos

Muitos livros antigos de casamentos abrem com um índice alfabético (maridos e mulheres, com a folha), e esse índice também está transcrito. Uma pesquisa diz se um casal está no livro.
Limite: o OCR desalinha as colunas — serve para saber **se** um nome está lá, não para emparelhar marido e mulher. Depois vai à folha.

## 5. Porque é que deu zero

Antes de concluir que um assento ou um livro não existe, verifica cada uma destas causas (todas aconteceram de verdade):

1. **OCR fraco** nesse livro (há letras que a transcrição não lê; cópias marcadas como "em mau estado").
2. **Acentos** (procura com e sem).
3. **Abreviaturas** e grafias antigas.
4. **Nota marginal ou mancha** a cortar o nome.
5. **Título de catálogo errado**: um livro chamado "crismas", "confirmações" ou "índices" pode conter o livro de batismos inteiro, com avós.
6. **Datas do título erradas**: um livro catalogado como "1570–1615" pode ter assentos de 1657. Confirma sempre a data **no próprio assento**.
7. **Freguesia "errada"**: casamentos celebrados numa ermida ou capela podem estar no livro da paróquia vizinha; o casamento pode estar registado na freguesia da noiva, na do noivo ou na do local da cerimónia.
8. **Testar a existência de um livro com nomes de família** (ver secção 2).
9. **Falso positivo inverso**: o apelido do pároco que assinou décadas de assentos aparece em todas as pesquisas desse apelido.

Quando nada disto explica o zero, a conclusão honesta é "não encontrado por esta via", não "não existe".

### Pesquisa de controlo
Antes de aceitar um zero, faz uma **pesquisa de controlo**: procura no mesmo livro e com o mesmo filtro algo que **tem** de lá estar (a fórmula «baptizei», o nome do pároco, a invocação da igreja). Se o controlo também der zero, o problema é a pesquisa ou a cobertura, não o teu antepassado. Regista o zero e o controlo no registo de pesquisas (`templates/registo-de-pesquisas.md`).

### Monocultura de corpus
Centenas de pesquisas numa só plataforma mostram o limite **da plataforma**, não do arquivo. Antes de declarar uma linha esgotada, confirma que passaste por pelo menos duas vias diferentes (texto completo, imagens folheadas, índice do arquivo, catálogo do DigitArq/Archeevo, sala de leitura).

## 6. Limites conhecidos

- A cobertura é desigual: há regiões transcritas desde o séc. XVI e outras (ex.: Açores antigos) quase só no séc. XX.
- A transcrição tem erros de leitura (anos trocados — um "mil oitocentos" num livro que acaba em 1727 —, nomes deformados). Cada facto importante deve ser confirmado no texto completo do assento e, de preferência, na imagem.
- A pesquisa não é uma prova de ausência.
- Na pesquisa de registos indexados (não a de texto completo), um parâmetro de coleção vazio no endereço pode dar erro: tira-o em vez de o deixar em branco.
- A sessão do FamilySearch expira (por exemplo, de um dia para o outro). Se a página mostrar "Entrar", pede à pessoa para iniciar sessão — o agente não escreve palavras-passe.
- Perfis da árvore colaborativa com **muitas fontes anexadas** podem dar pistas de uma geração — mas continuam a ser derivados: segue as fontes até à imagem.

## 7. Técnicas de escala (acrescentado na 0.2.1)

- **Paginar**: junta `&offset=N` (com `count=100`) ao endereço de pesquisa; a primeira página mostra só os primeiros cem resultados. Regista os lotes já lidos. A pesquisa devolve no máximo cerca de 1100 entradas: torna a pesquisa mais específica (lugar, livro, par de nomes) em vez de tentares recolher tudo.
- **Não automatizes o FamilySearch.** Os termos de uso (versão de 2023) proíbem descarga em massa, "scraping" e contornar controlos do site sem autorização escrita. Usa a pesquisa e a vista de transcrição normalmente, a ritmo humano, com a sessão da própria pessoa; não escrevas rotinas que percorram centenas de imagens nem chamadas diretas ao serviço interno. Para triagem em volume, usa os resultados que a pesquisa já devolve (paginados) e os índices alfabéticos. Pesquisa por pares (pai **e** mãe juntos): um só nome comum enche tudo de falsos positivos. Confirma os termos atuais antes de afirmar.
- **Cada imagem tem o seu ark**; mudar o parâmetro `i` não muda o texto. Para ler um livro inteiro é preciso o ark de cada imagem; na vista de filme, confirma o número da imagem no endereço e espera por ela (repete por vezes a imagem anterior).
- **Tabela de calibração** imagem → mês/ano por livro, guardada nas notas; relação fólio ≈ imagem + N nos livros com índice por fólio. Um livro de casamentos com índice alfabético por marido: ler primeiro o índice.
- **Usa um separador de cada vez**; dois em simultâneo bloqueiam o visualizador. Guarda o ponto de leitura e confirma-o ao retomar.
- **A pesquisa por ano (filtro de anos) devolve zero**; filtra por lugar e lê as datas no resultado.
- **Procura nomes raros de mulher entre aspas**; nomes de homem e ofícios dão ruído.
- **Onde há acentos, pesquisa as duas formas** e testa variantes deformadas do OCR («Pereira» lido «Pereyra» ou «Ferreira»).
- **Mais de uma plataforma**: quando o OCR de uma falha, o índice de outra pode dar o livro e a folha.
- **Livros mal catalogados**: um livro de «crismas» ou «índices» pode ser um livro de batismos completo; ver as primeiras imagens de um livro (às vezes há traslados de assentos mais antigos, copiados em visitação) antes de concluir que a série começa no ano do título.
- **A invocação da igreja e o nome do pároco** são as chaves de controlo mais seguras.
