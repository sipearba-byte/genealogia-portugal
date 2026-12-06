# genealogia-portuguesa

An agent skill for Claude (and other AI agents) that helps research ancestors in Portuguese records: mainland Portugal, Madeira and the Azores.

*Versão portuguesa: [README.md](README.md)*

## Why I made it

I started rebuilding my Madeiran family tree and found that the hard part isn't finding the parish book. It's reading it (16th-19th century handwriting, abbreviations, error-prone automatic transcriptions) and not linking the wrong person (namesakes, shifting surnames, the sibling who inherits the name of a child who died).

After several weeks with Claude's help the tree had more than 700 people, some back to the 16th century. This skill collects the method that worked and the mistakes that cost me the most time, so the next person doesn't repeat them.

## What it does

- Says where the books are for each parish (tombo.pt, DigitArq, ABM in Madeira, the Azores, FamilySearch) and where to start in each district.
- Teaches how to use FamilySearch full-text search: place filters, period formulas, control searches, and why a search can return zero without meaning the record doesn't exist.
- Offers a protocol for reading records with AI: faithful transcription, a blind second reading by another model, review of names and dates.
- Gives every link a proof grade (seen in the original, index only, probable, hypothesis, doubtful, refuted); three copies of the same record count once.
- Has a list of real pitfalls and a guide for when online records run out (reading rooms, dispensations, wills, inventories).
- Includes a Madeira 1500-1700 guide and a DNA guide for endogamous families.
- Ships dependency-free Python scripts: tree audit, GEDCOM export and an interactive HTML tree showing ancestors top-down (you at the top, then parents, grandparents…) with a detail panel when you click a person.
- Helps tell the story: fun facts, progress by generation and the family history in chapters.

The skill itself is written in European Portuguese, since the records are in Portuguese. Claude will still reply in English if you write in English.

## Install

- **Claude Code (plugin):** `/plugin marketplace add sipearba-byte/genealogia-portuguesa`, then `/plugin install genealogia-portuguesa@genealogia-portuguesa`. Update with `/plugin marketplace update`.
- **Other agents:** `npx skills add sipearba-byte/genealogia-portuguesa`.
- **Claude app:** download `genealogia-portuguesa.skill` and add it as a skill, if your plan allows it.
- **By hand:** copy the `genealogia-portuguesa/` folder into your agent's skills folder.

## Scripts

```bash
python genealogia-portuguesa/scripts/auditoria_arvore.py my-tree.json
python genealogia-portuguesa/scripts/json_para_gedcom.py my-tree.json tree.ged
python genealogia-portuguesa/scripts/gerar_arvore_html.py my-tree.json tree.html --raiz <id>
```

By default the GEDCOM and the page leave out anyone who may be alive (`--incluir-vivos` turns this off, for private use). Try them on the invented family in `exemplo/`, which has deliberate errors for the audit to catch.

## How it was made and what is missing

I wrote it with help from Claude (Anthropic) from a real case and tested it with 16 cases in Portuguese (two more, about how the conversation opens and about sources for getting to know each person, have not been run yet). Some parts are unverified (legal access periods, many archive rules); those are marked in the files. If you find a mistake, open an issue.

Good genealogy skills already exist, for example [sliday/genealogy-research](https://github.com/sliday/genealogy-research), the [Kinprove Portuguese recipe](https://github.com/Kinprove/genealogy-research-recipes) and [isaac-familysearch](https://github.com/desouzawizard/isaac-familysearch). This one doesn't try to replace them: it focuses on reading Portuguese records, Madeira and the Azores in depth, and giving the result back to the family.

## Privacy and ethics

Don't publish living people. Don't mass-republish archive or FamilySearch images, and respect each site's terms (don't automate collection). Records reveal foundlings, illegitimacy, slavery and poverty: handle them with care. This is not legal advice; for citizenship, only official certificates count.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: a lesson enters once it has been confirmed in more than one case, and never with real family names.

## License

MIT.
