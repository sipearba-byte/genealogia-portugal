# genealogia-portugal

**Uma skill para o Claude (e outros agentes de IA) que ajuda a descobrir antepassados em registos portugueses — continente, Madeira e Açores — com método de prova.**

> *English version: [README.en.md](README.en.md)*

## Porquê

Quase 90% dos livros paroquiais portugueses já estão online. Encontrar o livro já é fácil. O difícil é **lê-lo** (letra dos séculos XVI a XIX, abreviaturas, transcrições automáticas com erros) e **não errar** (homónimos, apelidos que mudam, crianças que morrem e cujo nome passa a um irmão).

Esta skill nasceu de um caso real: várias semanas a reconstituir uma árvore madeirense com mais de 800 pessoas, até ao século XVI, quase só com registos online e IA. O que aqui está é o método que resultou — e os erros que custaram caro, para que mais ninguém os repita.

Não deixes o passado da tua família morrer: as pessoas morrem, e a memória morre com elas. O que não foi escrito desaparece.


## Instalar

- **Claude Code (plugin):** `/plugin marketplace add sipearba-byte/genealogia-portugal` e depois `/plugin install genealogia-portugal@genealogia-portugal`. Para atualizar: `/plugin marketplace update`.
- **Outros agentes:** `npx skills add sipearba-byte/genealogia-portugal`.
- **Manual:** copia a pasta `genealogia-portugal/` para a pasta de skills do teu agente, ou carrega o ficheiro `.skill`.


## O que a skill faz

- Diz **onde estão os livros** da tua freguesia (tombo.pt, DigitArq, ABM na Madeira, Açores, FamilySearch) e as datas que mudam o que um assento contém.
- Ensina o agente a usar a **pesquisa de texto completo do FamilySearch** como um especialista: filtros de lugar, a invocação da igreja como filtro de freguesia, fórmulas por época, pesquisas de controlo, porque é que uma pesquisa dá zero.
- Um **protocolo de leitura com IA**: transcrição diplomática, segunda leitura cega por outro modelo, revisão de nomes e datas, extração para um esquema fixo.
- **Graus de prova a sério**: visto no original, só em índice, provável, hipótese, em dúvida, refutado — e grupos de independência (três cópias do mesmo assento contam uma vez).
- Uma **lista de armadilhas** reais (homónimos, a criança que morre e cujo nome passa ao irmão, alcunhas, apelidos que vêm da mãe ou do padrinho).
- **Quando o online acaba**: sala de leitura, dispensas, testamentos, inventários, róis de confessados, fontes fiscais, habilitações — com um guia próprio para a **Madeira de 1500–1700**.
- **ADN em famílias endogâmicas** (ilhas e aldeias): o que ajustar, o que não funciona, como usar os pais testados, e as mudanças recentes nas empresas.
- **Scripts** (Python, sem dependências): auditoria da árvore, exportação GEDCOM e uma **árvore interativa** em HTML — carregas num antepassado e sobes uma geração; cada pessoa tem um cartão com datas, ofício, curiosidades, grau de certeza e fontes.
- Um guia para escrever a **história da família** em capítulos.
- **11 casos de teste** em português (`genealogia-portugal/evals/`), focados no erro mais caro: afirmar mais do que as provas permitem.

## Porque é diferente

Já existem boas skills genéricas de genealogia (por exemplo [sliday/genealogy-research](https://github.com/sliday/genealogy-research), com o padrão de prova e avaliações), e recursos com conteúdo português, como a [receita portuguesa da Kinprove](https://github.com/Kinprove/genealogy-research-recipes) (acervos e escolha do registo) e a [isaac-familysearch](https://github.com/desouzawizard/isaac-familysearch) (percurso tombo.pt → DigitArq, pesquisas de controlo). Esta skill complementa-as em vez de as copiar: o foco é a leitura de assentos portugueses, as armadilhas reais de um caso com centenas de pessoas, a Madeira e os Açores em profundidade, as séries não paroquiais e a entrega à família.

## Instalar

**Claude (claude.ai / app):** descarrega `genealogia-portugal.skill` da página de *releases* e adiciona-o como skill na app do Claude (se a tua conta permitir skills).

**Claude Code e outros agentes compatíveis com Agent Skills:**
```bash
git clone https://github.com/<o-teu-utilizador>/genealogia-portugal
cp -r genealogia-portugal/genealogia-portugal ~/.claude/skills/
```

## Usar

Fala normalmente. Exemplos:
- *"O meu bisavô nasceu em 1902 numa freguesia de Viseu. Por onde começo?"*
- *"Tenho este batismo de 1748 [imagem]. Ajuda-me a ler e a perceber quem são os avós."*
- *"Pesquisei o casamento dos meus tetravós no FamilySearch e deu zero. Isso quer dizer que não existe?"*
- *"Vou à sala de leitura do arquivo na sexta. Prepara-me a lista."*

Mantém os dados da tua família **numa pasta tua, fora deste repositório**.

## Scripts

```bash
python genealogia-portugal/scripts/auditoria_arvore.py a-minha-arvore.json
python genealogia-portugal/scripts/json_para_gedcom.py a-minha-arvore.json arvore.ged   # por defeito omite pessoas possivelmente vivas (--incluir-vivos desliga)
python genealogia-portugal/scripts/gerar_arvore_html.py a-minha-arvore.json arvore.html --raiz <id> --titulo "A nossa família"
```
Formato do JSON em `genealogia-portugal/references/provas-e-organizacao.md`. Experimenta com a família inventada em `exemplo/arvore-exemplo.json` (tem erros de propósito para a auditoria apanhar). Abre `exemplo/arvore-exemplo.html` no browser para ver a árvore interativa; o botão «🌳 Vista de cima» mostra o leque de todos os antepassados (zoom, cores por ramo, geração, certeza ou «onde a linha pára», e os antepassados repetidos assinalados a dourado).

## Estrutura

```
genealogia-portugal/          ← a skill
  SKILL.md                     instruções principais
  references/                  arquivos, FamilySearch, ler assentos, leitura com IA, armadilhas, provas,
                               quando o online acaba, Madeira 1500–1700, ADN, privacidade
  scripts/                     auditoria, GEDCOM e árvore interativa (Python, sem dependências)
  templates/                   entrevista, registo de pesquisas, nota de sessão, sala de leitura,
                               pessoa, assento, história da família
  evals/                       casos de teste
exemplo/                      família inventada para testar
LICOES-NOVAS.md               o que se vai aprendendo (contribuições bem-vindas)
```

## Privacidade e ética

- Nunca publiques dados de pessoas vivas.
- Não republiques em massa imagens de arquivos ou do FamilySearch: lê-as com o teu acesso.
- Diz que usaste IA e que verificaste (princípios CRAIGEN; frase sugerida na skill).
- Os registos revelam expostos, ilegitimidade, escravatura e pobreza. São história, mas podem doer a quem está vivo.
- Isto não é aconselhamento jurídico. Para nacionalidade, o que conta são as certidões oficiais (IRN).

Detalhes em `genealogia-portugal/references/privacidade-e-etica.md`.

## Limitações

- A cobertura online é desigual (há regiões com transcrição desde o séc. XVI e outras sem nada).
- A transcrição automática erra. A skill obriga a confirmar, mas a responsabilidade pela árvore é tua.
- Endereços de arquivos mudam; se um falhar, o tombo.pt costuma ter o atual.

## Contribuir

Encontraste um truque que funciona num arquivo, uma fórmula de pesquisa, um endereço que mudou? Abre um *issue* ou um *pull request*, ou acrescenta em `LICOES-NOVAS.md`. Interessa especialmente quem conhece arquivos do continente e dos Açores.

## Licença

MIT — usa, adapta e partilha. Ver [LICENSE](LICENSE).

*Feito com a ajuda do Claude (Anthropic). Os factos e o método foram testados num caso real; os exemplos deste repositório são inventados.*
