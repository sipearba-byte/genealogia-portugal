# genealogia-portugal

**An agent skill for Claude (and other AI agents) to research Portuguese ancestry — mainland Portugal, Madeira and the Azores — with a proof-first method.**

> *Versão portuguesa: [README.md](README.md)*

## Why

Almost 90% of Portuguese parish registers are already online. Finding the book is easy now. The hard parts are **reading it** (16th–19th century handwriting, abbreviations, error-prone AI transcriptions) and **not getting it wrong** (namesakes, shifting surnames, children who died young and whose name was given to a younger sibling).

This skill comes from a real case: several weeks rebuilding a Madeiran family tree of 800+ people back to the 16th century, almost entirely from online records and AI. It packages the method that worked — and the mistakes that cost the most — so nobody has to repeat them.

Useful for anyone with Portuguese roots: Portuguese families, the diaspora in Brazil, the US, Venezuela, the Caribbean, and anyone tracing an ancestor for a citizenship file.


## Install

- **Claude Code (plugin):** `/plugin marketplace add sipearba-byte/genealogia-portugal`, then `/plugin install genealogia-portugal@genealogia-portugal`. Update with `/plugin marketplace update`.
- **Other agents:** `npx skills add sipearba-byte/genealogia-portugal`.
- **Manual:** copy the `genealogia-portugal/` folder into your agent's skills folder, or load the `.skill` file.


## What it does

- Tells the agent **where the books are** for a parish (tombo.pt, DigitArq district archives, Torre do Tombo, Madeira, Azores, FamilySearch).
- Teaches expert use of **FamilySearch full-text search**: place filters, period-specific search formulas ("baptizei", "recebi in facie", "falleceo"), and why a search returns zero.
- Helps **read the records**: what each record type gives, formulas, abbreviations, religious names, nicknames.
- Enforces a **proof standard**: every link has a source and a confidence level (proven / probable / doubtful).
- Runs every new link through a **pitfalls checklist** before accepting it.
- Explains **what to do when online records run out**: reading rooms, marriage dispensations, wills, foundlings, tax records, DNA, oral history.
- An **AI reading protocol** (diplomatic transcription, blind second reading by a different model, mandatory name/date review).
- Proper **proof levels** (seen in the original / index only / probable / hypothesis / doubtful / refuted) and independence groups.
- A **Madeira 1500–1700** guide and an **endogamy-aware DNA** guide.
- Ships **scripts** to audit a tree, export **GEDCOM**, and build an **interactive HTML family tree** (click an ancestor to go up a generation; each card shows dates, occupation, fun facts, confidence and sources), optionally hiding possibly-living people.
- **8 Portuguese evaluation cases** focused on overclaiming.

The skill itself is written in European Portuguese (the records are in Portuguese); Claude will still answer you in English if you ask in English.

## Install

**Claude apps:** download `genealogia-portugal.skill` from Releases and add it as a skill in the Claude app (if your plan allows skills).

**Claude Code / Agent Skills–compatible agents:**
```bash
git clone https://github.com/<your-user>/genealogia-portugal
cp -r genealogia-portugal/genealogia-portugal ~/.claude/skills/
```

## Scripts

```bash
python genealogia-portugal/scripts/auditoria_arvore.py my-tree.json
python genealogia-portugal/scripts/json_para_gedcom.py my-tree.json tree.ged   # living people are omitted by default (--incluir-vivos turns it off)
python genealogia-portugal/scripts/gerar_arvore_html.py my-tree.json tree.html --raiz <id>
# The page has a "Vista de cima" button: a zoomable fan chart of every ancestor, coloured by branch, generation, certainty or where the line stops; repeated ancestors are outlined.
```
Try them on the invented family in `exemplo/arvore-exemplo.json` (it contains deliberate errors).

## How it differs

It complements existing skills rather than copying them: [sliday/genealogy-research](https://github.com/sliday/genealogy-research) (general proof standard and evals), the [Kinprove Portuguese recipe](https://github.com/Kinprove/genealogy-research-recipes) (repositories and register choice) and [isaac-familysearch](https://github.com/desouzawizard/isaac-familysearch) (tombo.pt → DigitArq routing). Its focus is reading Portuguese records, real pitfalls from a large case, Madeira and the Azores in depth, non-parish series, and the family-facing deliverables.

## Privacy and ethics

Never publish living people. Don't bulk-republish archive or FamilySearch images. Records reveal foundlings, illegitimacy, slavery and poverty — handle with care. Not legal advice: for citizenship, only official certificates count.

## License

MIT. *Built with help from Claude (Anthropic). The method was tested on a real case; all examples in this repository are fictional.*
