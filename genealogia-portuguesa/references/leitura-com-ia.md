# Ler manuscritos com IA: protocolo

*Verificado em dezembro de 2026.*

## O que se sabe (e o que não se sabe)

- **Não existe nenhuma medição publicada** da taxa de erro de um modelo de IA em registos paroquiais portugueses. Os números que existem são de outros documentos e outras línguas. Por isso: **faz um piloto antes de confiar num livro** (secção 3).
- O modelo de reconhecimento de manuscritos aberto para português antigo é o **"Portuguese Handwriting 16th–19th centuries"** (projeto TraPrInq, no Transkribus): cerca de 5% de erro por carácter no seu conjunto de validação, treinado em processos da Inquisição (1536–1821). Mantém grafia e abreviaturas. Testado em registos paroquiais de Coimbra sem taxa publicada; a autora conclui que a revisão humana continua indispensável. A conta gratuita do Transkribus dá alguns créditos por mês (≈1 por página manuscrita).
- Em manuscritos ingleses dos sécs. XVIII–XIX, os modelos multimodais de topo já leem melhor do que o reconhecimento especializado (erros de 1–5% por carácter). O erro mais comum (~60%) é a **normalização**: o modelo escreve a forma mais provável em vez da que está no papel. Nomes e números são uma minoria dos erros — mas são os que importam.
- O erro inverso também existe: o modelo **inventa arcaísmos** que não estão na fonte.
- **Pedir ao mesmo modelo que se corrija não ajuda**, e corrigir só a partir do texto (sem a imagem) pode piorar.
- O que mais ajuda é **comparar leituras de modelos de famílias diferentes** e rever só onde discordam: num estudo em inglês, as divergências cobriram ~4% do texto e apanharam ~3/4 dos erros restantes.
- A transcrição automática do FamilySearch (texto completo) tem erros; o próprio FamilySearch manda verificar a imagem. Também troca papéis: num assento açoriano, deu à criança os pais da madrinha (relato de utilizadores). Usa-a só para encontrar o assento.
- **Quando duas ou três leituras concordam, podem estar todas erradas.** No estudo de 2026 com três modelos, cerca de 33 erros passaram por todos porque todos leram o mesmo errado. A concordância diminui a revisão, não a dispensa nos nomes, datas, pais e padrinhos.
- Os modelos têm enviesamento para o inglês: os números ingleses não se transferem diretamente para um pároco rural de 1640.

## Protocolo

1. **Segmentar**: um assento de cada vez (o nome na margem e a data são as âncoras). Em projetos grandes, ~1 em cada 6 "registos" extraídos automaticamente eram dois assentos fundidos — e o padrinho de um passava para o outro.
2. **Transcrição diplomática** primeiro: tal como está escrito, com as abreviaturas, sem corrigir. Marca `[?]` nas leituras incertas e `[ilegível]` no que não se lê. Nunca completes um nome "pelo contexto".
3. **Segunda leitura cega**: outro modelo, de outra família (ou o modelo do Transkribus como testemunha não-IA), sem ver a primeira leitura.
4. **Comparar** (`scripts/comparar_leituras.py`) e rever à vista só as divergências — e **sempre** nomes, datas e números, mesmo quando concordam.
5. **Expandir abreviaturas** com um glossário, guardando as duas formas (`Glz` → `Gonçalves`). Nunca normalizar apelidos.
6. **Extrair** para o esquema fixo do tipo de assento (`templates/assento.json`), com o trecho de origem em cada campo.
7. **Verificar**: campos obrigatórios presentes (ex.: batismo sem pai nem nota de "pais incógnitos" → suspeito), datas coerentes com o livro e com os assentos vizinhos, nenhum nome copiado do assento ao lado.
8. Marca o facto com `nivel: "transcricao"` até alguém confirmar na imagem; aí passa a `imagem`.

## Piloto por livro

Antes de processar um livro inteiro: 10–20 assentos lidos à vista por uma pessoa, comparados com a leitura do modelo. Regista a taxa de erros **em nomes, datas e filiações** (não por carácter). Se for alta, o livro é revisto assento a assento.

## Problemas de página

- Páginas com **duas colunas** (passaportes, bilhetes de identidade, róis): o modelo pode atribuir a uma pessoa o bloco de outra. Confirma a que coluna pertence cada bloco.
- **Notas marginais** (morte em criança, legitimação, casamento posterior) são lidas à parte e ligadas ao assento.
- **Cópias em mau estado**: o mesmo assento pode existir noutra cópia do livro (original e traslado); procura a outra.

## Divulgação

Quando partilhares, diz que a transcrição foi proposta por IA e verificada — ver `privacidade-e-etica.md`.
