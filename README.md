# genealogia-portugal

**Uma skill para o Claude (e outros agentes de IA) que ajuda a descobrir antepassados em registos portugueses — continente, Madeira e Açores — com método de prova.**

> *English version: [README.en.md](README.en.md)*

## Porquê

Quase 90% dos livros paroquiais portugueses já estão online. Encontrar o livro já é fácil. O difícil é **lê-lo** (letra dos séculos XVI a XIX, abreviaturas, transcrições automáticas com erros) e **não errar** (homónimos, apelidos que mudam, crianças que morrem e cujo nome passa a um irmão).

Esta skill nasceu de um caso real: várias semanas a reconstituir uma árvore madeirense com mais de 800 pessoas, até ao século XVI, quase só com registos online e IA. O que aqui está é o método que resultou — e os erros que custaram caro, para que mais ninguém os repita.

Não deixes o passado da tua família morrer: as pessoas morrem, e a memória morre com elas. O que não foi escrito desaparece.

## O que a skill faz

- Diz **onde estão os livros** da tua freguesia (tombo.pt, DigitArq, Torre do Tombo, Madeira, Açores, FamilySearch).
- Ensina o agente a usar a **pesquisa de texto completo do FamilySearch** como um especialista: filtros de lugar, fórmulas por época, porque é que uma pesquisa dá zero.
- Ajuda a **ler assentos**: o que cada tipo dá, fórmulas, abreviaturas, nomes religiosos, alcunhas.
- Impõe um **método de prova**: cada ligação com fonte e grau de certeza (provada / provável / em dúvida). Nada inventado passa por facto.
- Passa cada ligação por uma **lista de armadilhas** antes de a aceitar.
- Diz o que fazer **quando o online acaba**: sala de leitura, dispensas matrimoniais, testamentos, expostos, fontes fiscais, ADN, memória oral.
- Traz **scripts** para auditar a árvore (erros de cronologia, gerações em falta, duplicados, colapso de árvore) e exportar para **GEDCOM** (MyHeritage, FamilySearch, Ancestry), com opção de omitir pessoas possivelmente vivas.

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
python genealogia-portugal/scripts/json_para_gedcom.py a-minha-arvore.json arvore.ged --so-falecidos
```
Formato do JSON em `genealogia-portugal/references/provas-e-organizacao.md`. Experimenta com a família inventada em `exemplo/arvore-exemplo.json` (tem erros de propósito para a auditoria apanhar).

## Estrutura

```
genealogia-portugal/          ← a skill
  SKILL.md                     instruções principais
  references/                  arquivos, FamilySearch, ler assentos, armadilhas, provas, quando o online acaba, privacidade
  scripts/                     auditoria e exportação GEDCOM (Python, sem dependências)
  templates/                   entrevista à família, nota de sessão, lista da sala de leitura, ficha de pessoa
exemplo/                      família inventada para testar
LICOES-NOVAS.md               o que se vai aprendendo (contribuições bem-vindas)
```

## Privacidade e ética

- Nunca publiques dados de pessoas vivas.
- Não republiques em massa imagens de arquivos ou do FamilySearch: lê-as com o teu acesso.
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
