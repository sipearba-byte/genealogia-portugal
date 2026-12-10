# Alterações

## 0.3.3 — dezembro de 2026
Depois de uma segunda pesquisa com fontes.
- MyHeritage e Geni proíbem agentes de IA mesmo na conta da pessoa (termos de 2026): aí é a pessoa que navega. A Ancestry proíbe acesso acima do uso humano normal.
- Abreviaturas: mais apelidos, meses (7bro a Xbro), ordinais que não são meses, abreviaturas ambíguas, algarismos que se confundem e numerais romanos, com fonte.
- Repositório Genealógico Nacional: endereço, cobertura e método.
- ADN: estado da 23andMe, da Ancestry e da FamilyTreeDNA em 2026; GEDmatch para segmentos e «Are Your Parents Related?».
- Texto completo do FamilySearch fora do Labs, sem lista pública de coleções; saídas de IA das plataformas são fontes derivadas.
- `evals/`: caso novo `myheritage-agente-ia`.
- `privacidade-e-etica.md`: tabela «Agentes de IA e termos de cada plataforma» e o que fazer quando a pessoa pede para ignorar os termos.

## 0.3.2 — dezembro de 2026
Vindas de uma pesquisa real na Madeira.
- ABM: as descrições por assento dão muitas vezes os pais; pesquisa avançada por código de referência e título; nomes deformados; itens que mostram folhas vizinhas.
- `construir-a-arvore.md`: Madeira no século XX e cuidados com figuras públicas e terceiros.
- Armadilha 50 (o nome que muda) e regra para anotações sensíveis de catálogo.
- `scripts/auditoria_arvore.py`: a opção `--todos` não funcionava.
- De uma árvore real com mais de 700 antepassados diretos: livros restritos no FamilySearch que abrem no ABM sem conta, pesquisa por endereço no Archeevo, grafias normalizadas no índice, índices alfabéticos no fim dos livros, índices do MyHeritage que vêm do ABM; no FamilySearch, pesquisar pelo nome do pai para achar irmãos, datas exatas e mapa imagem → ano; nova secção «Árvores grandes» em `construir-a-arvore.md`.
- Da continuação da mesma pesquisa: a pesquisa pelos pais só funciona em coleções indexadas por nome; imagens duplicadas e números desfasados; ler um assento difícil no FamilySearch e no arquivo; imagens restritas que estão públicas no arquivo; no ABM, prefixo curto do código e base do número da imagem por livro; em «Árvores grandes», dois assentos à vista para subir de grau, livro anterior que não existe, corrigir o nome pela fonte, pistas refutadas e rendimento real da leitura.
- Depois de uma pesquisa com fontes (dezembro de 2026): prazos de acesso corrigidos (DL 16/93, art. 17.º; Lei 26/2016; Lei 58/2019, art. 17.º); base legal da transferência do registo civil (DL 324/2007, art. 15.º); leituras concordantes que podem estar todas erradas; texto completo do FamilySearch que troca papéis; aviso do ABM sobre descrições recentes por rever; endereço da plataforma dos Açores.

## 0.3.1 — dezembro de 2026

- Guia novo `references/construir-a-arvore.md`: ordem geral, ciclo geração a geração, quando parar, passar achados para o ficheiro, arrumar material.
- A resposta curta já não se aplica quando se pede o passo a passo; ao falar de uma terra inclui sempre a linha sobre os livros.
- Valores esperados de ADN partilhado por parentesco.
- `familysearch-texto-completo.md`: a regra «um separador de cada vez» estava errada. Corrigida para «um separador por leitor»: três leitores em livros diferentes funcionaram ao mesmo tempo. Nova secção 8, «Vários agentes em paralelo» (um agente por livro, o agente propõe e quem coordena confirma, registar também os zeros, ritmo humano).
- O mesmo ficheiro: o filtro de lugar pára no concelho; cartões de alvo a meio de um filme marcam outro livro (recalibrar a fórmula imagem → ano); páginas em branco a separar anos; qualidade do texto automático que muda dentro do mesmo filme.
- Mesmo ficheiro, depois de uma segunda ronda de quatro agentes: livros sem texto automático (leitura à vista, cerca de uma hora por alvo), procurar primeiro o índice alfabético do livro, rolos mistos com cartões, painel de índice ligado à imagem errada, como navegar no visualizador, anos por extenso, assento de regularização.
- `ler-assentos.md`: a janela de anos em que os casamentos nomeiam os avós (com princípio e fim), usar um casal já conhecido como pais de noivos, certidões de outra freguesia copiadas no assento.
- Depois de testes com vários modelos: limite de 3 agentes em paralelo; só índice nunca é `prob`; datas contraditórias dão `duv`; armadilha 44 passa a `hip`.
- `armadilhas.md` (44-46): apelido trocado pelo texto automático, duas leituras da mesma avó em assentos irmãos, duas mulheres homónimas na mesma geração.
- Depois de 1283 execuções de backtest em seis modelos (78% de critérios cumpridos com a skill contra 47% sem ela): bloco novo no `SKILL.md`, «Regras que não podem faltar na resposta», com graus, abreviaturas, dispensas, ADN e limites de uso das plataformas. Foi a alteração que mais rendeu em todos os modelos testados.
- `familysearch-texto-completo.md`: décima causa de um zero (o livro está no filme mas não em texto completo — folhear o filme antes de mandar a pessoa ao arquivo); como citar uma imagem de forma que se consiga seguir (número do visualizador e `ark`, nunca «item 2, imagem 131»); assentos que saltam de imagem começam pelas notas marginais na transcrição automática.
- `armadilhas.md` (28, reescrita): a filiação escrita num óbito é das informações mais fracas do assento; quando contradiz o casamento do próprio, ganha o casamento e guardam-se as duas leituras.
- `armadilhas.md` (47-49), vindas de um segundo teste cego num casamento de 1743: a transcrição automática pode fundir o nome do pároco com o do noivo e criar um antepassado que nunca existiu; um `ark` que te deram pode abrir noutra imagem; não expandas uma abreviatura só porque o filho usa esse nome.
- `arquivos-por-regiao.md` e `curiosidades-e-motivacao.md`: factos verificados (Decreto de 19 de agosto de 1859, regulamentado pelo Decreto de 2 de abril de 1862; Código de 1917 cân. 1076 e Código de 1983 cân. 1091).
- `scripts/auditoria_arvore.py`: dois defeitos encontrados ao correr numa árvore real de 742 pessoas — os avisos repetidos passam a vir agrupados por tipo (`--todos` mostra tudo) e duas pessoas sem pais registados deixam de contar como duplicados.
- `evals/`: dois casos novos, `obito-contradiz-casamento` e `citacao-que-se-segue`.

## 0.3.0 — dezembro de 2026
- Fontes: nova linha sobre emigração para a Guiana Inglesa, Trindade e Suriname (com o que está verificado e o que não) e a cota-padrão do Registo Geral de Presos.
- Exemplo público: `exemplo/familia-inventada.html` (+ `.json`, gerador e capturas de ecrã), uma família totalmente inventada de 254 antepassados em 9 gerações, para mostrar o resultado final sem expor ninguém real. Passa na auditoria do próprio repositório.
- Árvore: cabeçalho mais compacto (a árvore ganha cerca de um terço mais de ecrã); notas e ajuda passam para a legenda. Teste novo que garante que o exemplo gera e audita sem avisos.

## 0.2.9 — dezembro de 2026
- Árvore: «Abrir tudo», «+ geração» e «Só o lado…» já não encolhem tudo até ficar ilegível; a vista fica legível, centrada em ti, e podes afastar com o zoom. Com a árvore muito afastada, as etiquetas das gerações escondem-se em vez de se empilharem. Quando há muitas pessoas abertas, a página sugere ver só um lado ou um ramo.
- A nota sobre antepassados nos dois lados passa a ter o mesmo estilo das outras dicas.

## 0.2.8 — dezembro de 2026
- Árvore interativa: ao abrir mostra só a pessoa, os pais e os avós (antes abria tudo em árvores pequenas). O resto abre-se com «+», «+ geração» ou «Abrir tudo».
- Ver um ramo de cada vez: botões «Só o lado do pai (N)» e «Só o lado da mãe (N)» com o número de antepassados diferentes de cada lado, e «Ver só este ramo» no painel de qualquer pessoa. «Os dois lados» volta à vista completa.
- O painel diz «Ainda sem datas conhecidas» quando falta nascimento e óbito.

## 0.2.7 — dezembro de 2026
- Nova referência `fontes-para-conhecer-a-pessoa.md`: onde procurar o que os livros paroquiais não dizem (prisão política e crime comum, Inquisição, serviço militar, passaportes e emigração para o Havai, jornais, água e levadas, memória oral), com o estado de cada fonte («verificado» ou «por verificar») e um método para quem morreu a trabalhar quando não há lista nominal.
- Honestidade sobre as levadas: não se encontrou lista de trabalhadores; a skill dá caminhos indiretos (ofício, causa de morte, jornal, oral, escrituras de heréus).
- `guiao-entrevista-familia.md`: secção «Além dos livros». `SKILL.md`, `quando-o-online-acaba.md` e `curiosidades-e-motivacao.md` apontam para a nova referência.
- Novo caso de teste `fontes-para-conhecer-a-pessoa` e duas frases de disparo (e uma de não-disparo).

## 0.2.6 — dezembro de 2026
- Árvore interativa refeita: em vez do leque, uma árvore clássica de cima para baixo (a pessoa de partida no topo, os pais por baixo, depois os avós, e assim até ao fim), com a geração escrita em cada linha («Avós · 2.ª geração · 4 pessoas»).
- Carregar numa pessoa abre um painel com datas, lugares, ofício, curiosidades, certeza e fontes (em baixo, no telemóvel); o caminho até à pessoa-raiz fica realçado.
- Em árvores grandes só se abrem as primeiras gerações; cada cartão com mais antepassados mostra um «+N» para abrir essa linha, e há «+ geração» / «− geração», «Ver tudo» e «Início». A pesquisa por nome abre o caminho até a pessoa.
- Legenda simples (linha do pai / da mãe, certeza, onde a linha pára, antepassado repetido). Corrigido o bug que impedia os cliques (captura do ponteiro).

## 0.2.5 — dezembro de 2026
- `SKILL.md`: nova secção «Como responder à primeira pergunta» (resposta curta a perguntas abertas, uma só pergunta, com opção por defeito). Surgiu do primeiro teste real da instalação, em que a skill disparou mas respondeu com o método todo e três perguntas.
- Novo caso de teste `abertura-pergunta-curta`.
- README: número de casos de teste corrigido.

## 0.2.4 — dezembro de 2026
- `curiosidades-e-motivacao.md`: nova secção «Perguntar sem cansar» (uma pergunta de objetivo no início, perguntas a meio só em bifurcações reais e com opção por defeito, perguntas de gosto no fim de um bloco, respeitar o «não me perguntes nada»).
- `SKILL.md`: uma linha a apontar para essa secção.

## 0.2.3 — dezembro de 2026
- `armadilhas.md` (39-43): leituras diferentes da data de um batismo (assento vizinho), o mesmo nome com grafias diferentes, testar crenças da família com tabela «contra / a favor», apelidos de aparência estrangeira, a árvore de um parente como confirmação independente.
- `condicao-social-e-escravatura.md`: sinais de estatuto num assento e que fontes esperar.
- `arquivos-por-regiao.md`: receita do Archeevo, cópia integral em vez de narrativa, dispensas depositadas no Arquivo da Diocese, listas de passageiros dos EUA.
- `adn-e-endogamia.md`: não colar credenciais de ADN em sites de terceiros.
- `poupar-tempo-e-quando-bates-num-muro.md`: limites das tarefas agendadas (nuvem, sem browser nem login).
- Fonte: segunda passagem pelas mensagens do utilizador e pelas correções do assistente no chat de pesquisa original.

## 0.2.2 — dezembro de 2026
- `armadilhas.md` (34-38): índices que dão a um homem os avós maternos dos filhos, batismo não é nascimento, testar hipóteses de irmãos com as vidas dos pais, pesquisas de texto completo inconsistentes (zero sem controlo não é ausência), assumir o erro e corrigir o dossiê na hora.
- `poupar-tempo-e-quando-bates-num-muro.md`: nova secção «Sessões longas sem supervisão» (não perguntar quando o utilizador pede, quando parar mesmo assim, pedidos a arquivos só depois de esgotar as outras plataformas).
- Fonte: leitura das mensagens do utilizador e das correções no chat de pesquisa original.

## 0.2.1 — dezembro de 2026
- Lições de mais de 90 sessões de um caso real passam para as referências:
  - `armadilhas.md`: homónimos em cadeia, o mesmo homem com apelidos diferentes, apelidos como desambiguadores, «de sua mãe», árvores colaborativas e correspondências copiadas, filiações sem nó criado na árvore.
  - `familysearch-texto-completo.md`: paginação, varrimento por chamada interna com expressão regular, um ark por imagem, tabelas de calibração, livros mal catalogados.
  - `ler-assentos.md`: ordens de visitação que mudam o conteúdo dos assentos, dispensas como teste (grau igual, uma só via, afinidade), leitura com ampliação.
  - `provas-e-organizacao.md`: auditoria de dispensas, backups, ids únicos antes do GEDCOM, registo de negativos firmes e não firmes.
  - `quando-o-online-acaba.md`: prazos e custos de reproduções, passaportes, expostos, testamentos de mão comum.
  - Nova referência `condicao-social-e-escravatura.md`.
- Correção apanhada pelo backtest: 4.º grau canónico = trisavós comuns (não bisavós); o ADN para escravatura tem limites e já não é apresentado como «a via que responde».
- Removida a sugestão de varrer o FamilySearch por chamadas automáticas: os termos de uso proíbem recolha em massa. A skill recomenda uso humano normal.
- Inspirado no estudo de skills de outros países: frases de teste de disparo (`evals/trigger-queries.json`), cláusula de âmbito na descrição, estados de conclusão, modelos de plano de pesquisa (com círculo FAN) e de argumento de prova, script `comparar_leituras.py` com testes.
- Árvore interativa: nova «Vista de cima», um leque zoomável com todos os antepassados (cores por ramo/geração/certeza/onde a linha pára, antepassados repetidos a dourado, rato e toque).
- Nova referência `recursos-em-portugues.md`; corrigidas afirmações não confirmadas (redirecionamentos do DigitArq, plataformas de Porto/Braga/Coimbra, prazos de acesso).
- Nova referência `curiosidades-e-motivacao.md` (como contar curiosidades e mostrar progresso por geração) e campo «Curiosidades e progresso» na nota de sessão.
- Nova referência `por-distrito.md`: por onde começar em cada distrito, ilhas incluídas, com o que não foi confirmado marcado.
- Revisão independente: scripts passam a proteger por defeito pessoas possivelmente vivas (também as sem datas), usam códigos neutros na página HTML e têm `--incluir-vivos` para desligar; princípio 9 (termos das plataformas); corrigidos Porto/Braga/Coimbra, 1859/1732, grau e ADN nos casos de teste, títulos e contagens.
- Plugin e marketplace (`.claude-plugin/`), validados com `claude plugin validate`; instruções de instalação nos README.
- READMEs reescritos em tom mais direto, com a nota de uso de IA; CONTRIBUTING.md e modelo de *issue* «Lição nova»; secção «Melhorar a skill» (o agente propõe partilhar lições, só com autorização do utilizador).
- 5 casos de teste novos (FamilySearch sem automatizar, por distrito, curiosidades, melhorar a skill, árvore grande). Com a skill passam todos os critérios; sem a skill, o caso «melhorar a skill» falha por completo e os de Viseu, curiosidades e árvore grande falham em pontos específicos.
- Os scripts avisam que a proteção de vivos não cobre texto livre (notas, curiosidades, fontes).
- Nova referência `saltos-entre-freguesias.md` (o que fazer quando a linha muda de terra sem ponte documentada).
- Nova referência `poupar-tempo-e-quando-bates-num-muro.md`: alvos estreitos, pontos de paragem, escolha do modelo e o que fazer quando já nada se encontra (comunidades, web, arquivo, ADN).
- Recomendação de modelo por tarefa e de ferramentas de pesquisa (Tavily, Parallel) em `poupar-tempo-e-quando-bates-num-muro.md`; pistas das comunidades em `recursos-em-portugues.md`.
- 3 casos de teste novos: dispensa-grau-pista, visitacao-avos-antes-1732, escravatura-apelido-dono.

## 0.2.0 — dezembro de 2026
- Graus de prova novos (`orig`, `indice`, `prob`, `hip`, `duv`, `refut`), níveis por facto e grupos de independência; o padrão de prova (GPS) e a análise de fontes de Mills.
- Novas referências: leitura com IA (protocolo), Madeira 1500–1700, ADN e endogamia.
- Arquivos atualizados: DigitArq unificado (2025), Archeevo, tombo.pt, datas de 1536/1563/1859/1911, coleções só de índice.
- Pesquisa de controlo, monocultura de corpus e invocação da igreja como filtro de freguesia.
- Divulgação do uso de IA (CRAIGEN).
- Novo script: árvore interativa em HTML. Auditoria e GEDCOM lidam com os novos graus (ligações refutadas não são desenhadas).
- Novos modelos: registo de pesquisas, assento, história da família.
- 8 casos de teste em português. Primeira ronda (4 casos, com e sem a skill): 12/12 critérios com a skill, 10/12 sem. O modelo base já é bom nos princípios gerais; a skill acrescenta sobretudo a pesquisa de controlo, a marcação de transcrições não verificadas e o conhecimento específico de Portugal.
- Lições novas tiradas do caso real: pesquisar frases do pároco, medir a cobertura pela lista de livros, José/João, distinguir descoberta de confirmação, priorizar o que sobe gerações.

## 0.1.0 — dezembro de 2026
- Primeira versão: SKILL.md, sete referências, dois scripts (auditoria e GEDCOM), quatro modelos, família de exemplo inventada.
