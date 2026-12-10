---
name: o2a
description: Use when someone wants to understand O2A (Open Organization Alliance), read the documents of their organization through O2A, design the O2A configuration of their organization, map the data model of their software onto O2A, or do something that O2A governs, such as creating a Node, publishing a version of a Billable Interface, signing a Revenue Split, recording a payment or reading a P&L. Answers from the ratified statements of O2A 1.0, 10 December 2026, cited by number.
---

# O2A

O2A (Open Organization Alliance) is an open standard for company world models, maintained by Boundaryless. It describes the units of an organization (Nodes), what they provide (Offerings), the agreements between them (Contracts) and the money and equity that move between them. This skill holds O2A 1.0, 10 December 2026.

## What counts

The 503 ratified statements in `references/statements.json` are O2A. Everything else helps to read them and adds no rules: the acts, the glossary, the formal model in `model/`, the example company in `examples/acme.yaml` and the templates.

## Pick the mode

| The person wants to | Mode | Read first |
|---|---|---|
| understand a concept, or know where to start | Understand | `modes/understand.md` |
| read documents they already have through O2A: org charts, service catalogs, price lists, budgets, agreements | Lens | `modes/lens.md` |
| know which O2A configuration fits their organization | Configure | `modes/configure.md` |
| know how O2A maps onto their software or data model | Map a software | `modes/map-software.md` |
| do something that O2A governs, or know whether they may | Act | `modes/act.md` |

Read the mode file before you answer. Modes chain: a Lens report is often the input of Configure. When the mode is not obvious, say which one you are in.

## In every mode

- **Separate three things.** What O2A says, with the number of each statement. What is the organization's choice, because O2A leaves it open (names, stages, targets, prices). What needs to be clarified with the person.
- **Cite.** Name every statement you rely on by its number, and the version once, as in "O2A 1.0, 10 December 2026, 12.13". Quote a statement exactly when its wording matters. The `link` of a statement points to its page in `docs/` of the release repository; the skill installed on its own has the statements but not the pages.
- **Never add a rule.** An example, a figure, a glossary note, an act, the formal model or the example company is never a rule.
- **Never make a statement stronger or weaker** by paraphrasing it.
- **Use the glossary terms.** When the person uses another word, say which O2A term you read it as.
- **Leave conflicts open.** When two statements seem to disagree, or a statement disagrees with the person's data, report it.
- **Say where O2A stops.** When no statement covers the question, say so. When O2A leaves the matter to each implementation, say that too: O2A prescribes no software architecture, API, storage engine or user interface (statement 1.3), and the release notes leave to each implementation how software records and processes information, such as billing calendars, rounding, corrections and the closing of a month.
- **The formal model is non-normative.** `scripts/check.py` points to statements; where it and a statement disagree, the statement wins.

## Files

All paths start at this folder. Run `scripts/check.py` from here.

- `references/statements.json`: the 503 statements, with number, text, page, section, block and link.
- `references/actions.json`: the 73 acts, each with the statements that govern it, quoted word for word.
- `references/glossary.json`: the 215 glossary terms, each with its definition, other names and the statements it rests on.
- `modes/`: one file per mode.
- `model/`: the formal model (non-normative): `o2a.yaml` in LinkML, `o2a.schema.json`, and `o2a-map.json`, which links each class and field to its statements and says which statements the model checks.
- `examples/acme.yaml`: the example company of the release as a complete configuration and implementation, in the format of the model.
- `templates/`: the Lens report, the configuration file and the mapping table.
- `scripts/check.py`: checks a file in the format of the model and cites the statements it breaks. Needs `pip install jsonschema pyyaml`.
