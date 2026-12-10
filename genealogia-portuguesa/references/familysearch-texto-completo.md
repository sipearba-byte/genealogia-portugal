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
- **Duas frases entre aspas funcionam como OU**, não como E. Para exigir os dois termos, põe `+` antes de cada um (`+"Manoel Gomes" +"Anna"`); `-` exclui; `?` e `*` são curingas (não dentro de aspas nem no início da palavra). Uma frase entre aspas pode aceitar uma palavra pelo meio: confirma o nome no assento.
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
- **Um filme pode ter vários livros.** Cartões de alvo a meio do filme («COMEÇO», título e anos do volume seguinte) marcam a mudança de livro. A fórmula imagem → ano só vale dentro de um volume: recalibra a seguir a cada cartão.
- **Anos em falta dentro de um livro.** Uma sequência de páginas em branco entre dois anos (por exemplo, de um ano para o ano a seguir ao seguinte) significa que esse ano não está neste filme. Procura-o noutro livro ou noutro arquivo, não releias o mesmo.
- **A qualidade do texto automático muda dentro do mesmo filme**: o mesmo livro pode ter um troço bem lido e outro (às vezes décadas seguidas) quase ilegível. Mede-o logo: lê o texto de uma imagem por década e anota onde é preciso ler à vista.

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

10. **O livro existe no FamilySearch mas não em texto completo.** Muitos livros antigos estão
    digitalizados no filme e não entraram na transcrição automática: a pesquisa dá zero e as imagens
    estão a dois cliques. **Antes de mandares a pessoa ao arquivo, folheia o filme no próprio
    FamilySearch** (`familysearch.org/search/film/<número>`, caixa «Imagem» para saltar).

Quando nada disto explica o zero, a conclusão honesta é "não encontrado por esta via", não "não existe".

### Citar uma imagem de forma que se consiga seguir
Cita o **número de imagem tal como o visualizador o mostra** (`Imagem 131 de 597`) e, de preferência,
o `ark` da imagem. «Filme X, item 2, imagem 131» não se segue: a numeração por item não é a do filme,
e quem for confirmar vai parar a outro livro e a outro século. Uma citação que não se consegue seguir
não é melhor do que não ter citação.

### Assentos que saltam de imagem
Quando um assento começa no fim de uma página e acaba na seguinte, a transcrição automática da
imagem seguinte costuma começar pelas **notas marginais** dessa página e só depois dar a continuação.
Lida de seguida, parece que a continuação pertence ao assento seguinte — e atribuem-se os pais à
pessoa errada. Confirma sempre na imagem onde acaba cada assento.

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
- **Um separador por leitor.** Dois leitores (ou dois agentes) a mexer no mesmo separador baralham-se e o visualizador repete ou salta imagens. Cada leitor no seu separador, cada um num livro diferente, funcionou com três em simultâneo no caso real. Se o visualizador começar a repetir a imagem anterior ou a ficar sem texto, fecha o separador menos rentável e continua com menos. Guarda o ponto de leitura de cada separador e confirma-o ao retomar.
- **O filtro de anos funciona, mas engana** (verificado a 8 de dezembro de 2026): os anos são tirados do texto (um livro de 1797-1812 aparece com «1860, 1931») e uma boa parte das páginas não tem ano nenhum (numa pesquisa, cerca de um terço), por isso desaparece ao filtrar. Filtra primeiro por lugar; usa o ano só para reduzir, nunca para concluir que não há.
- **Verificado no mesmo dia:** `+"Manoel Gomes" +"Anna Roza"` deu 4.523 resultados; sem os `+`, 702.808. O filtro de lugar vai até ao concelho (na Madeira aparecem também algumas entradas com nome de paróquia na mesma lista).
- **A pesquisa por ano (filtro de anos) devolve zero**; filtra por lugar e lê as datas no resultado.
- **O filtro de lugar pára no concelho**: não há filtro por freguesia, e uma frase sem filtro de lugar devolve milhões de resultados (Brasil incluído). Para ficar só numa freguesia, junta à frase a invocação da igreja ou o nome do pároco, ou vai diretamente ao livro.
- **Procura nomes raros de mulher entre aspas**; nomes de homem e ofícios dão ruído.
- **Onde há acentos, pesquisa as duas formas** e testa variantes deformadas do OCR («Pereira» lido «Pereyra» ou «Ferreira»).
- **Mais de uma plataforma**: quando o OCR de uma falha, o índice de outra pode dar o livro e a folha.
- **Livros mal catalogados**: um livro de «crismas» ou «índices» pode ser um livro de batismos completo; ver as primeiras imagens de um livro (às vezes há traslados de assentos mais antigos, copiados em visitação) antes de concluir que a série começa no ano do título.
- **A invocação da igreja e o nome do pároco** são as chaves de controlo mais seguras.

## 7b. Atalhos que renderam numa pesquisa de 700 antepassados (dezembro de 2026)
- **Pesquisa de registos por nomes e anos**, lendo o texto da página de resultados, é muito mais rápida do que percorrer o painel «Índice de imagens» de um filme (incompleto, datas misturadas, nomes estragados).
- **Pesquisa só pelo nome do pai** (sem a mãe), na freguesia e nos anos certos: aparecem os irmãos, e o batismo de um irmão confirma o casal quando o do antepassado não se encontra. Isto só funciona nas coleções indexadas por nome: em várias coleções da Madeira a pesquisa pelos pais deu zero por a coleção não estar indexada assim, e esse zero não prova nada.
- Para casamentos, a data exata no filtro (`q.marriageLikeDate.exact=true`) corta os homónimos de outros anos.
- **A numeração das imagens desfasa-se** (cartões, imagens repetidas ou em falta). Antes de mandar ler um intervalo, faz um mapa imagem → mês/ano com pontos lidos a cada 15 a 30 imagens, e corrige-o quando um ponto não bate. Há imagens duplicadas (duas seguidas com a mesma página) e o número no endereço pode estar um abaixo do que o visualizador mostra: confere sempre o fólio ou a data no assento antes de citar.
- **Uma cópia «em mau estado» no FamilySearch pode estar legível no arquivo**, e o contrário também: no caso real, uma leitura feita no ABM estava errada e a do filme do FamilySearch acertou. Quando um assento importa e a letra é difícil, lê-o nas duas fontes; três leituras concordantes resolvem.
- **Imagens restritas** (só num centro FamilySearch ou biblioteca afiliada): antes de mandar a pessoa a um centro, procura o mesmo livro com imagem pública no arquivo (na Madeira, o ABM).
- Com vários leitores no mesmo browser, um separador em segundo plano pode ficar com a janela a zero e não mostrar a imagem: fecha-o e abre outro.

## 8. Vários agentes em paralelo (acrescentado na 0.3.1)

Num caso real, três agentes leram ao mesmo tempo três livros diferentes e encontraram os pais de vários casais numa hora. O que resultou:

- **Um agente, um livro, um separador, uma lista curta de alvos** (5 a 10 casais, com ano aproximado e as imagens onde procurar). Nunca dois agentes no mesmo livro.
- **Dá a cada agente o mapa imagem → ano** já conhecido e diz-lhe onde estão os troços de texto mau, para que leia à vista só aí.
- **O agente propõe, quem coordena confirma.** O agente devolve a transcrição do trecho, a imagem e o grau («só texto automático» ou «à vista»). Só entra na árvore depois de alguém conferir esse texto; o que vem só do texto automático entra como `duv` ou `indice`, nunca como `orig`.
- **O agente regista também o que não encontrou** e em que imagens procurou; é isso que mostra que o casal casou noutra freguesia ou antes da série.
- **Ritmo humano.** Paralelo não quer dizer automático: cada agente navega na interface normal, imagem a imagem, sem rotinas nem chamadas diretas ao serviço (princípio 9). **No máximo 3 agentes ou separadores ao mesmo tempo, mesmo que a pessoa peça mais**: explica o limite e organiza o resto em rondas.
- **Começa por um agente que descubra onde estão os livros** (catálogo, filme e número de imagens) das freguesias vizinhas antes de lançar os leitores: poupa leituras em livros errados.
- Usa o modelo médio nos leitores e reserva o mais forte para quem decide as identidades (ver `poupar-tempo-e-quando-bates-num-muro.md`).
- **Muitos livros não têm texto automático nem índice** («Não há indexação disponível para esta imagem»). Aí `get_page_text` só devolve números de miniaturas, e a leitura é à vista, com captura e zoom. Conta com cerca de uma hora por alvo e escolhe poucos alvos por agente. Confirma logo na primeira imagem se há texto; se não houver, avisa quem coordena antes de gastar tempo.
- **Procura primeiro o índice alfabético do próprio livro** (costuma estar nas primeiras imagens, depois da capa e de um cartão «ÍNDICE»): dá a folha de cada noivo e poupa percorrer o livro. Num livro foliado, calibra folha ≈ imagem − N. Os índices só chegam até ao ano em que foram feitos; o que casou depois não lá está.
- **Um rolo pode ser misto**: cada volume traz batismos, casamentos e óbitos, com cartões («COMEÇO», «CONTINUA NO ROLO SEGUINTE», «FIM») e títulos («Título dos defuntos»). Localiza a secção de casamentos de cada volume antes de saltar para um ano.
- **O painel «Índice de imagens» pode estar ligado à imagem errada** (apareceram nomes de 1780 num livro que acaba em 1752). Não o uses como confirmação de data.
- **Navegação no visualizador**: abrir o endereço com `?i=N` mostra a grelha de miniaturas; um duplo clique numa miniatura pode abrir a imagem errada. O que funcionou: triplo clique na caixa «Imagem N», escrever o número, Enter. O zoom mantém-se ao mudar de imagem (volta ao ecrã inteiro antes de ler), e o filtro de contraste melhora umas páginas e estraga outras. Depois de abrir uma imagem, espera cerca de 10 s antes da primeira captura.
- **Anos por extenso confundem-se** («quarenta» e «cinquenta»): confirma pelo assento vizinho ou pela folha.
- **Um segundo assento do mesmo casal pode ser regularização**: no caso real, o mesmo casal aparece em 1649 e em 1661 (registo posterior de um casamento feito numa ermida com licença). Conta como um só casamento e não uses o segundo como confirmação independente.
- **Pais da noiva e nome da noiva podem não coincidir com o que se esperava** (lida «Luiza» onde se esperava «Maria»): regista a leitura da imagem e deixa a divergência escrita.
- **A vista de texto completo é outra vista.** Em livros que têm texto automático, abre-se por «Este filme está disponível na Pesquisa de Texto Completo» (`?view=fullText`); a vista normal mostra só um «Índice de imagens» que pode ter datas erradas. A transcrição é incompleta e desordenada (só cerca de 5–7 de 8–10 assentos por imagem), por isso «não encontrado» nunca é prova negativa. Atenção à numeração: o total de imagens pode diferir entre as duas vistas (611 contra 575).
- **O número do índice pode ser o fólio, não o assento** (Ribeira Brava: imagem ≈ fólio + 25). Confirma-o lendo o fólio impresso no canto superior da página direita. Em letra antiga o 3 e o 9, e o 5 e o 6, confundem-se no índice: confirma sempre no corpo.
- **Um índice por marido e outro «do resto do livro»**: alguns livros têm um índice do primeiro período e outro, a meio do livro, para os casamentos posteriores, listando cada casal sob os dois nomes. Procura o casal também pelo nome da mulher.
- **Abreviaturas de índice**: Glz/Gliz = Gonçalves, Roiz = Rodrigues, Frz/Friz = Fernandes, Mtz = Martins. Um índice que só traz o 1.º nome do noivo obriga a ler todas as linhas com esse nome.
- **Nem todo o paralelo rende**: nas rondas com livros sem texto automático e com tinta atravessada, 10 leitores à vista trouxeram poucos assentos. Escolhe primeiro os livros com texto.
- **Sondar o painel de transcrição com `find`.** Em livros com texto automático, a ferramenta de busca no DOM («Moura», «Ignacio») custa cerca de uma décima parte de ler o painel e diz se vale a pena abrir a imagem; confirma depois com zoom à vista. Dá falsos positivos (padrinhos, homónimos) e falha se o nome estiver mal grafado (testa «Mora», «Moira»).
- **O texto automático também erra datas e nomes**: «Luiza» lida «Lima» ou «Luiza 1», «mil setecentos e vinte e cinco» lido como 1737. Quando um batismo «parece» fora de idade, relê o ano à vista antes de concluir que há dois irmãos do mesmo nome.
- **Imagens restritas.** Muitas séries do Arquivo Regional da Madeira com DGS de 9 dígitos (10xxxxxxx) abrem só em Centros FamilySearch («Imagem com restrição»). Abre a imagem 1 antes de planear leituras; o catálogo não avisa. Alternativa: o arquivo (ABM) com a cota do livro.
- **O catálogo pode trocar os títulos** (um item «crisma/índices» que é um livro de batismos; duas cópias do mesmo livro, uma «em mau estado» e outra limpa). Vê as duas.
- **Lotes curtos e notas imediatas.** O visualizador bloqueia depois de 3 a 10 mudanças de imagem; um lote de 4–5 capturas que falha perde-as todas. Faz 2–3 por lote e escreve a transcrição logo a seguir. Se o separador ficar sem resposta mais de 40 s, fecha-o e abre outro. Dois separadores a navegar o mesmo filme ao mesmo tempo agravam o bloqueio.
- **O «+» do visualizador dá resolução real; o zoom da captura não.** 2 a 3 cliques em «+» chegam para margens e datas; para filiações, 3 a 4, arrastando a imagem. A roda do rato não faz scroll nem zoom. O modo «ecrã inteiro» do visualizador pode bloquear o separador.
- **Um índice de batismos só por inicial do nome próprio e incompleto** (acabou antes do fim do livro; falhou um batismo que existia) não prova ausência: depois de um zero no índice, varre as margens das imagens do período. O mesmo vale para índices de casamentos que só trazem o 1.º nome do noivo.
- **Segundo casamento como pista do primeiro.** Um assento que diga «viúvo de F.» prova que F. existiu e morreu antes dessa data, e dá os pais do viúvo (e os avós), mesmo quando o primeiro casamento não se encontra.
- **Distingue a pesquisa de ritmo humano da escala dos agentes.** Foram lançados cerca de 45 agentes numa manhã, em ondas de 2 a 3. Mais de 3 leitores em simultâneo bloqueiam o visualizador, repetem imagens e perdem capturas; e cada onda gastou entre 10 e 25 minutos por agente para poucos assentos. O que rende é o alvo certo (batismos com texto automático, controlo de homónimos, confirmações à vista), não o número de agentes.
