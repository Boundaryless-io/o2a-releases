# Formal model

**O2A 1.0 · 10 December 2026**

The release comes with a formal model: O2A written so that software can read it. With it you can check a file that describes an organization and see which statements the file breaks. The model is non-normative. The statements are O2A: where the model and a statement disagree, the statement wins.

## What it is

The model renders the constructs of O2A, such as Nodes, Offerings, Contracts and Wallets, as classes with fields, lists of values and rules. Every class and field cites the statements it renders, so a problem found in a file always leads back to a statement.

It is in the folder [`formal`](https://github.com/Boundaryless-io/o2a-releases/tree/main/formal) of the repository of the release. The [guide for agents](15-o2a-for-agents.md) uses it to check the files it writes.

## The formats, and who each one is for

The model is written once, in LinkML, and the other formats are generated from it, so they always say the same thing.

| Format | What it holds | Use it if |
|---|---|---|
| LinkML (`o2a.yaml`) | the model itself: classes, fields, lists of values and rules, each with the statements it renders | you want to read the model, or generate another format from it |
| JSON Schema (`o2a.schema.json`) | the fields, the lists of values and the rules | you write software, in any language, and want the check in your tests or your pipeline |
| SHACL (`o2a.shacl.ttl`) | the fields, the rules, and the class of the object each reference points to | your data is in RDF or in a knowledge graph |
| OWL (`o2a.owl.ttl`) | the classes and their hierarchy | you work with ontology tools, or link O2A to another vocabulary |
| RDF and JSON-LD (`o2a-statements-and-terms`) | the 503 statements and the 215 glossary terms, each with an identifier | you want to point at a statement or a term from your own data |

Three more files help to read the rest. `o2a-map.json` says which statements each class and field renders, and gives the status of every statement. `coverage.md` gives the same status as a table. `example-company.yaml` is the example company of the pages as data.

We chose LinkML as the source because one model in a plain YAML file gives all the other formats, and people can read it without special tools. JSON Schema is there because most software teams already use it. SHACL and OWL are there for those who keep their data as linked data.

## What it checks, and what it leaves to reading

A file describes an organization at one moment, like a photograph. The model checks what a photograph can show, such as a Contract between at least two party Nodes (12.1), or a Configuration Artifact that is unlocked only when every artifact it depends on is Validated or Iterated (3.14). The tool `check.py` of the guide for agents adds checks between objects.

Some statements speak of what a photograph cannot show, and you check them by reading:

- **Order in time.** Nodes, Offerings and Contracts can be created only after their configuration basis exists (3.36). The file shows them, and does not show which came first.
- **History.** A published Billable Interface version is immutable (9.13). The file holds the version as it is today, and does not show whether it changed.
- **Who decided.** Someone decides an authored value (2.5). The file holds the value, and does not say who decided it.
- **Sums.** A Cap Table totals exactly 10,000 basis points (20.5). The model describes the shape of the data and does no sums.
- **Definitions.** A statement such as "A Node can represent a team, department, business unit…" (4.2) says what a word means: there is nothing to check.

`check.py --unchecked` lists these statements, and `coverage.md` gives the status of every statement.

## Readings of the model

Where a statement leaves a detail unsaid and the model has to choose, the choice is written in the model and adds no rule to O2A. There are three:

- Fixed Allocation (10.12) charges its fixed amount to each consuming Node.
- When a Bundle is offered to external Nodes, CA-GTMACC (3.8) applies to the owner of each component.
- What holds for a Unit Type none of whose stages CA-GTMACC lists, O2A does not say, and the model leaves it open.

## Check a file

Write your organization in a YAML or JSON file in the format of the model. The example company is a complete file to start from. Then pick the check that fits your tools:

- **With the guide for agents:** `python kit/skills/o2a/scripts/check.py your-file.yaml`, after `pip install jsonschema pyyaml`. It names the statement behind every problem it finds.
- **With LinkML:** `linkml-validate -s formal/o2a.yaml -C OrganizationData your-file.yaml`, after `pip install linkml`.
- **With SHACL:** turn the file into RDF with `linkml-convert`, then check it with `pyshacl`. The README of the folder gives the two commands.

## Identifiers

Each statement and each term has an identifier, for example `o2a:S336` for statement 12.13. A statement keeps its identifier when its number changes. The identifiers are names for now: their addresses do not open in a browser yet.
