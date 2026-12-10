# O2A for agents

O2A 1.0 · 10 December 2026

This file tells an agent how to help a person or an organization with O2A: to understand it, to read their own documents through it, to design their configuration, to map their software onto it, and to do the things it governs.

It works for any agent that reads files, such as Claude, Codex, Cursor or an agent of your own. Claude users can also install the skill in `kit/skills/o2a`, which holds the same instructions and files.

## What O2A is

O2A (Open Organization Alliance) is an open standard for company world models, maintained by Boundaryless. It describes the units of an organization (Nodes), what they provide (Offerings, Billable Interfaces, Bundles), the agreements between them (Purchases, Revenue Splits, Joint Ventures, Investments) and the money and equity that move between them (Wallets, payments, Direct Transfers, loans, P&L, Cap Tables).

## What counts

The 503 ratified statements in `kit/skills/o2a/references/statements.json` are O2A (the same file is also at the root of the release repository). The pages, the examples about an invented company, the figures, the glossary, the actions index and the formal model help to read them and add no rules.

## Pick the mode

| The person wants to | Mode | Read first |
|---|---|---|
| understand a concept, or know where to start | Understand | `kit/skills/o2a/modes/understand.md` |
| read documents they already have through O2A: org charts, service catalogs, price lists, budgets, agreements | Lens | `kit/skills/o2a/modes/lens.md` |
| know which O2A configuration fits their organization | Configure | `kit/skills/o2a/modes/configure.md` |
| know how O2A maps onto their software or data model | Map a software | `kit/skills/o2a/modes/map-software.md` |
| do something that O2A governs, or know whether they may | Act | `kit/skills/o2a/modes/act.md` |

Read the mode file before you answer. Modes chain: a Lens report is often the input of Configure. When the mode is not obvious, say which one you are in.

The mode files name the other files from the skill folder, `kit/skills/o2a/`: `references/actions.json` is `kit/skills/o2a/references/actions.json`. Run the commands they give from that folder.

## In every mode

- **Separate three things.** What O2A says, with the number of each statement. What is the organization's choice, because O2A leaves it open (names, stages, targets, prices). What needs to be clarified with the person.
- **Cite.** Name every statement you rely on by its number, and the version once, as in "O2A 1.0, 10 December 2026, 12.13". Quote a statement exactly when its wording matters. When the context matters, read the page around a statement at its `link`, a page in `docs/` of the release repository; the skill installed on its own has the statements but not the pages.
- **Never add a rule.** An example, a figure, a glossary note, an act, the formal model or the example company is never a rule.
- **Never make a statement stronger or weaker** by paraphrasing it.
- **Use the glossary terms.** When the person uses another word, say which O2A term you read it as.
- **Leave conflicts open.** When two statements seem to disagree, or a statement disagrees with the person's data, report it.
- **Say where O2A stops.** When no statement covers the question, say so. When O2A leaves the matter to each implementation, say that too: O2A prescribes no software architecture, API, storage engine or user interface (statement 1.3), and the release notes leave to each implementation how software records and processes information, such as billing calendars, rounding, corrections and the closing of a month.
- **The formal model is non-normative.** `kit/skills/o2a/scripts/check.py` points to statements; where it and a statement disagree, the statement wins.

## Files

| File | What it holds |
|---|---|
| `kit/skills/o2a/references/` | the 503 statements with number, text, page, section, block and link; the 73 acts with the statements that govern them, and the 215 glossary terms with their definitions, other names and statements |
| `kit/skills/o2a/modes/` | one file per mode |
| `kit/skills/o2a/model/` | the formal model, non-normative: LinkML source, JSON Schema, and a map from classes and fields to statements |
| `kit/skills/o2a/examples/acme.yaml` | the example company as a complete configuration, in the format of the model |
| `kit/skills/o2a/templates/` | the Lens report, the configuration file and the mapping table |
| `kit/skills/o2a/scripts/check.py` | checks a file in the format of the model and cites the statements it breaks (`pip install jsonschema pyyaml`) |

In the release repository, `statements.json` and `docs/` at the root hold the statements again and the pages, with their examples and figures.

## Version

This kit is generated from the release it sits in, and it changes with it.
