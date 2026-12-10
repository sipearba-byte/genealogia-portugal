# Construir a árvore, do princípio ao fim

Lê isto quando a pessoa pede «guia-me», «passo a passo», quando traz achados para pôr em ficheiro ou quando já tem muito material desarrumado.

## 0. A ordem geral
1. Os vivos (nomes, datas, terras, papéis em casa).
2. Registo civil, desde 1911: nascimentos, casamentos e óbitos. Passam para os arquivos distritais ou regionais os livros de óbitos com mais de 30 anos, de casamentos com mais de 50 e de nascimentos com mais de 100 (DL 324/2007, art. 15.º: só livros já informatizados, em lotes de cinco em cinco anos); o resto está na Conservatória do Registo Civil (certidão ao balcão ou em civilonline.mj.pt, paga). As transferências podem estar atrasadas: confirma onde está o livro.
3. Livros paroquiais, antes de 1911. Quem nasceu em 1905 tem batismo na paróquia, não registo civil.

**Atalho:** o óbito ou o casamento civil de alguém nascido antes de 1911, mas que casou ou morreu depois, pode dar os pais e a naturalidade. É muitas vezes mais barato do que procurar o batismo.

Antes de pesquisar, fixa a **freguesia**: um concelho tem várias. Vê no tombo.pt os livros de cada uma e qual o arquivo (Viseu: Arquivo Distrital de Viseu, no DigitArq; Madeira: ABM).

## 1. O ciclo de cada geração
Para subir de uma pessoa para os pais dela, repete sempre os mesmos passos:

1. **Parte do que está documentado**: nome, terra e data aproximada da pessoa.
2. **Escolhe o documento que diz os pais.** Normalmente o casamento (dá pais, naturalidades e muitas vezes idades); se não casou ou não o encontras, o batismo, o óbito ou os batismos dos filhos.
3. **Encontra o livro** (tombo.pt, depois o arquivo ou o FamilySearch) e **vê a imagem**.
4. **Escreve logo no ficheiro**: os pais, o grau de cada ligação, a fonte com livro e imagem.
5. **Calcula onde procurar a seguir**: ano do casamento menos a idade dá o batismo (aproximado); o casamento dos pais costuma estar antes do batismo do primeiro filho (começa pelos 1 a 2 anos antes desse filho e alarga); a naturalidade diz a freguesia.
6. **Confirma com o batismo da pessoa** antes de subir mais: tem de bater com os pais do casamento. Se não bater, a ligação fica `duv`.

Se um passo falhar, do mais barato para o mais caro: variantes do nome; datas mais largas (a idade pode falhar 5 anos ou mais); o óbito, o casamento e os batismos dos filhos, que dizem a naturalidade; folhear as imagens; freguesias vizinhas; irmãos e padrinhos.

**Quando parar:** quando percorreste os anos prováveis na freguesia indicada e nas vizinhas, e os documentos alternativos não deram nada. Escreve o que procuraste (livro, anos, imagens), o resultado e o que falta ver; deixa a ligação como `hip` e segue por outro ramo.

Quando o pedido é explícito («passo a passo»), dá os passos completos, geração a geração, com o documento e o que ele dá. A regra da resposta curta é para perguntas abertas sem pedido de guia.

**Do tombo.pt à imagem** (percurso verificado a 8 de dezembro de 2026): distrito, concelho, freguesia; na página da freguesia há as séries (nascimentos, casamentos, óbitos) com os anos de cada livro; o nome do livro abre o visualizador do arquivo (no DigitArq abre sem iniciar sessão). Para citar, guarda o nome do ficheiro mostrado em baixo (por exemplo `PT-ADSTR-PRQ-...-0002_m0007.jpg`) e o número da imagem.

Antes de dar um livro como perdido (incêndio, falta): vê no tombo.pt e no catálogo do FamilySearch se foi fotografado antes da perda, e se há duplicados ou extratos no arquivo diocesano.

## 2. Passar os achados para o ficheiro
| Situação | Como registar |
|---|---|
| Imagem do assento vista por ti ou pela pessoa | `nivel: imagem`, ligação `orig`; em `notas`, quem leu. Se não viste a imagem, diz que o grau assenta na leitura da pessoa. |
| Certidão em casa | Pede para a fotografar e diz de que livro é cópia. Se é fotocópia do assento, conta como `imagem`. Se é uma certidão passada por extrato ou copiada à mão, é derivada: `nivel: transcricao`, ligação `indice`, até ver o assento. |
| Índice que concorda com uma imagem já vista | Facto à parte, `nivel: indice`. Se o índice é do mesmo assento, usa o mesmo `grupo` (não é prova nova). Se é de outro assento (batismo, além do casamento), outro `grupo`. Não baixa nem sobe o `orig`. |
| Só memória da família | Cria a pessoa se houver ao menos um nome e a relação, com ligação `hip` e um facto `nivel: oral` com quem contou e quando. |
| Data de um batismo | Em `nascimento` com `"tipo": "batismo"`. Não ponhas datas estimadas para quem o documento não data. Ser nomeado como avô não prova que estava vivo. |
| Nome incompleto | Escreve o que se sabe («Manuel (apelido desconhecido)»). Não completes o apelido. |
| Quem pede a árvore e os vivos | Entram, para a árvore ter ponto de partida (os scripts omitem vivos ao exportar). Se faltar o nome, «Eu». |
| Geração em falta (sabe-se que é bisneta, não por que avô) | Não inventes o elo. Pergunta, ou cria a pessoa em falta com nome «(desconhecido)» e a ligação `hip`. |

Cada ligação precisa de um facto que a diga: no `texto` desse facto escreve a relação tal como está («filho de…»). Depois corre `scripts/auditoria_arvore.py`.

## 3. Arrumar material já acumulado
Não passes tudo a limpo de uma vez. Por esta ordem:

1. **Uma pasta com três coisas**: a árvore num só sítio, `imagens/` e as notas. A árvore pode ser o `arvore.json` (que tu preenches e verificas por ela), uma folha de cálculo (colunas: pessoa, pai, mãe, grau, fonte) ou um programa como o Gramps (gratuito). Não obrigues um amador a editar ficheiros ou correr scripts.
2. **Nome das imagens**: `ano_tipo_pessoa_freguesia_img.jpg` (ex.: `1884_casamento_JoaoTeste_SaoExemplo_img57.jpg`). Captura sem livro nem número de imagem vai para `imagens/por-identificar/`.
3. **Começa pela linha direta**, de ti para cima, uma geração de cada vez. Para cada ligação pergunta: «que documento diz isto e onde está?». Sem resposta, fica `hip`.
4. **Os cadernos não se deitam fora**: numera-os e cita a página em `notas`.
5. **Colaterais depois.** Termina a sessão com três próximos alvos escritos.

## 4. Uma prenda para a família
Árvore e uma página de história, só com o que está confirmado (o resto assinalado como «pensamos que»). Os scripts escondem os vivos por defeito; para uma prenda privada, com o acordo dos próprios, usa `--incluir-vivos` (senão a avó não aparece) e não a publiques na internet. Com quem não é genealogista, fala em «visto no original», «só num índice», «ainda por confirmar», não em códigos nem nomes de scripts.

## 5. Casos que se repetem
- **Não se sabe a freguesia do casamento, mas há filhos:** diz que a data pede livros paroquiais (antes de 1911); encontra o batismo (ou a certidão) de um filho, que dá a freguesia dos pais; depois procura o casamento nessa freguesia (e na da noiva) nos anos antes do primeiro filho.
- **Exposto** (criança deixada na roda ou à porta, sem pais declarados): lê o assento inteiro e as margens; livros de expostos da câmara ou da Misericórdia; casamento e óbito posteriores; reconhecimento ou perfilhação. Diz que muitas vezes não se passa daqui.
- **Foi para o Brasil e não voltou:** passaportes no arquivo distrital ou regional (Madeira: ABM; confirma os anos da série); do lado brasileiro, listas de passageiros e de imigrantes (Arquivo Nacional, museus e arquivos estaduais), registo civil brasileiro e registos consulares; para a vida dele, recenseamento militar e jornais. Não prometas saber o fim nem inventes a vida.
- **Porto Santo** é um concelho de uma só freguesia (Nossa Senhora da Piedade).

## 6. Continuar noutra conversa e poupar créditos
No fim de cada sessão guarda a árvore, uma nota (achados, zeros, próximos três alvos) e o registo de pesquisas na mesma pasta. Na sessão seguinte abre uma **conversa nova** e lê só essa pasta; é mais barato do que arrastar uma conversa longa. Se tens acesso à pasta, lê-a tu em vez de pedir à pessoa para colar.

Para o MyHeritage e outros sites: o GEDCOM toma a última palavra como apelido; quando o apelido são duas ou mais palavras («da Silva», «Costa Pimenta»), acrescenta o campo `apelido` à pessoa.
- **Dois casamentos com o mesmo nome:** três hipóteses a testar: o mesmo homem viúvo; um filho (também de um casamento anterior ao primeiro que conheces); um homónimo.
- **Ultramar (Cabo Verde e outros):** do lado de lá, o arquivo nacional do país, o registo civil local e as coleções do FamilySearch dão muitas vezes a naturalidade em Portugal. Quem foi como militar, funcionário ou degredado pode não ter passaporte.
- **Madeira no século XX:** ABM (Archeevo) primeiro: casamentos civis e batismos com averbamentos. Um item pode mostrar as folhas erradas ou um assento cortado: vê os itens vizinhos. Os perfis da árvore do FamilySearch trazem por vezes a ligação direta ao ABM.
- **Figuras públicas e terceiros:** só antepassados falecidos; filiações incógnitas, doenças ou prisões não vão para nada que se partilhe; diz que a ponte até às pessoas vivas assenta em informação pública, se for o caso.

## 7. Árvores grandes: crescer sem estragar
Do mesmo caso real (uma árvore de mais de 700 antepassados diretos, trabalhada com vários leitores):
- **Conta só antepassados diretos.** Antes de dizer «+2», confirma que o casal novo está na linha direta: num lote, um casal bem documentado era de um ramo colateral e não mudava a contagem.
- **Escolhe as pontas soltas pelo retorno**, não pela ordem da família: livros com imagem e índice, sítios ainda pouco trabalhados, casamentos que nomeiam pais e avós. Uma ponta numa freguesia com livros ilegíveis fica para o pedido ao arquivo.
- **Trabalha por lotes**: os leitores propõem (com livro e imagem), outro leitor confere às cegas, só depois se aplica. Faz cópia de segurança da árvore antes de cada lote e conta outra vez depois.
- **Revê os rótulos herdados.** Uma árvore importada mistura «provado» por imagem e por índice. Uma auditoria encontrou filhos nascidos antes do casamento dos pais, pais com 6 a 16 anos e duas pessoas fundidas numa: separa os rótulos antes de crescer.
- **Dois assentos à vista para subir de grau.** Um casamento que nomeia os pais é um só assento: a proposta fica em espera até haver outro (batismo do próprio, casamento de um irmão com os mesmos pais, batismo de um neto que nomeia os avós). Um irmão identificado só por ter pais com os mesmos nomes é inferência: diz-o e confirma por outro lado.
- **Quando o livro anterior não existe** (o assento diz que faltam anos, ou o arquivo não tem o volume), a linha fecha nesse livro: regista-o e passa para outra ponta. Os óbitos e os casamentos dos irmãos dessa geração podem ainda dar os pais.
- **Corrige o nome pela fonte.** Uma árvore herdada tem nomes que nenhum assento dá. Quando os assentos dizem outro nome ou apelido, regista o do assento e guarda o outro como variante.
- **Uma pista refutada fica escrita**, com o porquê, para ninguém a repetir.
- **Conta com o rendimento real:** na leitura à vista de livros dos séculos XVII e XVIII sem texto automático, três horas deram três casais novos. Uma margem difícil lida com zoom alto pode pedir seis ecrãs por imagem. Usa estes números para escolher as pontas.
- **Diz sempre o número de antepassados diretos** no início de cada atualização: é o que a pessoa quer saber.
