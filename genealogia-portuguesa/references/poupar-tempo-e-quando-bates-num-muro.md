# Poupar tempo e tokens, e o que fazer quando bates num muro

Lições de um caso real em que semanas de pesquisa com IA gastaram muito limite de utilização. Quase tudo isto evita-se com um plano curto e alvos estreitos.

## Poupar tempo e limite
- **Alvos estreitos, não pedidos abertos.** «Procura o casamento de X em Y, entre 1840 e 1860» rende; «descobre a minha família» queima o limite. Uma pesquisa sem supervisão, com um modelo caro, pode gastar o limite de horas em minutos, porque cada passo acumula contexto.
- **Dá pontos de paragem**: «para depois de 15 pesquisas e resume». Quem pesquisa sozinho sem limite repete o que já tentou.
- **Começa pelas notas que já existem** (estado, becos fechados, lista de alvos) antes de pesquisar. Já aconteceu anunciar uma «descoberta» que estava registada desde há semanas.
- **Usa o modelo certo.** O modelo mais barato serve para recolher, transcrever e formatar; reserva o mais forte para decidir identidades (este homem é aquele?), resolver contradições e rever. Um modelo caro a navegar páginas, passo a passo, é desperdício.
- **Pesquisa de texto completo antes das imagens**, casamentos antes de batismos, índices alfabéticos antes de folhear (ver `familysearch-texto-completo.md`).
- **Prepara a lista de pesquisas exatas** quando o browser não está ligado: poupa tokens depois.
- **Não repitas o que já deu zero**: regista o zero e o controlo (`templates/registo-de-pesquisas.md`).
- **Cuidado com varrimentos automáticos** que enchem de falsos positivos e podem violar os termos dos sites (princípio 9).
- Se a tua conta tiver créditos ou um limite que se repõe, confirma como funcionam **antes** de gastar o limite principal.

## Sessões longas sem supervisão
- Se o utilizador disser que não quer perguntas durante um período («não me perguntes nada na próxima hora»), não perguntes. Decide o razoável, trabalha por blocos, escreve as dúvidas e as decisões numa lista e entrega tudo no fim com um balanço curto.
- Mesmo assim, para e deixa a decisão ao utilizador quando for irreversível, custar dinheiro, enviar mensagens ou submeter pedidos a um arquivo em seu nome, ou exigir uma palavra-passe.
- Fecha cada bloco com os ficheiros atualizados (notas, árvore, lista de pedidos), porque o utilizador pode voltar de outro dispositivo e não ver o que se passou.
- **Tarefas agendadas correm na nuvem, numa sessão nova**: sem a memória da conversa e **sem o teu browser nem as tuas sessões iniciadas** (por exemplo, a do FamilySearch). Funcionam com o computador desligado, mas só servem para fontes abertas (contexto histórico, catálogos públicos, arquivos sem login). O que exige login ou a leitura de imagens no teu browser tem de ser feito ao vivo. Escreve o pedido agendado como se o agente não soubesse nada: estado da árvore, regras de prova, o que já foi tentado e as cotas.
- **Antes de pedir reproduções a um arquivo**, procura o mesmo assento nas outras plataformas, que muitas vezes o mostram grátis (no caso real, cinco de sete pedidos previstos eram desnecessários). Junta os pedidos num só e confirma o custo.
- Os limites e as janelas promocionais dos planos mudam: confirma-os na página oficial antes de os usares para um trabalho pesado.

## Que modelo usar (recomendação, sem benchmark rigoroso)
Não existe uma medição publicada do que cada modelo gasta em genealogia; isto vem da experiência de um caso real e dos preços de API (dezembro de 2026: o modelo médio custa cerca de metade do modelo seguinte, e este cerca de metade do topo; nos planos com limites a proporção exata não é pública, por isso mede o teu gasto).
| Tarefa | Modelo |
|---|---|
| Pesquisar, abrir páginas, ler índices, copiar dados, formatar notas, ficheiros e GEDCOM | o modelo médio (por exemplo Sonnet 5.5) chega |
| Transcrever letra legível; segunda leitura | o modelo médio |
| Decidir se dois nomes são a mesma pessoa, resolver contradições, auditorias de coerência e de dispensas | um modelo mais forte (por exemplo Opus 5.5), só nestas passagens curtas |
| Letra muito degradada (séc. XVI–XVII) | testa primeiro o médio; sobe se errar nomes ou datas |
| Revisão final de um texto para a família | um modelo mais forte, uma vez |
O erro mais caro: deixar um modelo de topo a navegar sozinho páginas e imagens. No caso real, uma pesquisa sem supervisão com o modelo de topo gastou o limite de 5 horas em minutos.

## Ferramentas de pesquisa na web
Se o agente tiver uma ferramenta de pesquisa, usa-a em vez de abrir sites um a um. Exemplos com plano gratuito: **Tavily** (pesquisa, extração e crawl; créditos mensais gratuitos) e **Parallel Search** (grátis, sem conta). Dica útil: o Reddit e outros sites bloqueiam muitas vezes a leitura direta, mas uma pesquisa filtrada por domínio (por exemplo, só `reddit.com`) devolve os excertos dos fios, que muitas vezes bastam para saber o que as pessoas dizem. Abrir o fio completo falha com frequência; nesse caso abre-o tu no browser. Tudo o que vem da web é pista, não prova, e tem de ser confirmado.

## Quando bates num muro
Primeiro verifica que é mesmo um muro (pesquisa de controlo, outra plataforma, outra grafia; ver `familysearch-texto-completo.md` e `saltos-entre-freguesias.md`). Depois, por ordem de custo:
1. **Outras fontes não paroquiais** (`quando-o-online-acaba.md`): testamentos, inventários, dispensas, recrutamento, passaportes, expostos.
2. **Pergunta a quem sabe.** Estas comunidades têm gente que já viu o mesmo problema: o grupo Azores Genealogy (Google Groups, em inglês), a comunidade do FamilySearch, o r/Genealogy e o r/geneapro, e grupos regionais de Facebook. Escreve a pergunta **sem nomes de vivos** e só com o essencial (freguesia, época, o que já tentaste). Um agente de IA muitas vezes não consegue abrir o Reddit: nesse caso és tu quem lê as respostas e as traz.
3. **Pesquisa na web** (o próprio agente, com a ferramenta de pesquisa; se tiveres ligada uma ferramenta como o Tavily, melhor). Serve para blogues de genealogia, teses e artigos locais, sobretudo para contexto e fontes novas, não como prova de filiação.
4. **O arquivo**: sala de leitura, pedido de reproduções (`templates/lista-sala-de-leitura.md`), e-mail ao arquivo com a cota exata.
5. **ADN** para o século XIX em diante (`adn-e-endogamia.md`).
6. **Sabe parar.** Uma linha que fecha num exposto ou num livro perdido é um resultado: regista onde fecha e o que a poderia reabrir.

Quem instala ferramentas (extensões, MCP) és tu, não o agente: o agente pode sugerir, mas deves tu decidir e conferir o que instalas.
