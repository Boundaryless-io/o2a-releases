# Formal model (non-normative)

A machine-readable rendering of O2A in LinkML, with JSON Schema, SHACL and OWL generated from it. Every class and field cites the statements it renders. The statements are O2A: where the model and a statement disagree, the statement wins.

## What it covers

The model has 73 classes, and one more, `OrganizationData`, that holds the lists of a file. Of the 503 statements, 263 are checked: each is a class, a field, a list of values or a rule of the model, and when a file breaks one the check names the statement. 152 more are written in the model as comments, because they tie several objects together or speak of events over time. 88 stay outside the model: definitions, permissions and events that a picture of the data cannot show. The checker of the agent kit (`kit/skills/o2a/scripts/check.py`) adds checks between objects for some of the statements the model does not check. [coverage.md](coverage.md) gives the status of every statement.

## Files

| File | What it holds |
|---|---|
| [o2a.yaml](o2a.yaml) | the model in LinkML, the source of everything else |
| [o2a.schema.json](o2a.schema.json) | JSON Schema, generated: the fields, the lists of values and the rules |
| [o2a.shacl.ttl](o2a.shacl.ttl) | SHACL shapes, generated: the fields, and the class of the object each reference points to |
| [o2a.owl.ttl](o2a.owl.ttl) | OWL, generated: the classes and their hierarchy |
| [o2a-statements-and-terms.ttl](o2a-statements-and-terms.ttl) | the statements and the glossary terms in RDF and SKOS, also in [JSON-LD](o2a-statements-and-terms.jsonld) |
| [o2a-map.json](o2a-map.json) | for each class and field, the statements it renders; for each statement, its status |
| [example-company.yaml](example-company.yaml) | the example company of the pages as data in the format of the model, also in [RDF](example-company.ttl) |
| [identifiers/statements.csv](identifiers/statements.csv), [identifiers/terms.csv](identifiers/terms.csv) | the identifier of each statement and term, with its number, text or definition |
| diagrams | the classes of each page and their links, in Mermaid: [Configuration](diagrams/configuration.md), [Nodes](diagrams/nodes.md), [Offerings](diagrams/offerings.md), [Contracts](diagrams/contracts.md), [Payments](diagrams/payments.md) |

## Identifiers

Each statement and each term has an identifier in the namespace `https://w3id.org/o2a/`, for example `o2a:S336` for statement 12.13 and `o2a:Acceptance` for the term acceptance. A statement keeps its identifier when its number changes; [identifiers/statements.csv](identifiers/statements.csv) gives the passage from one to the other. The identifiers are names: their addresses do not open in a browser yet.

## Check a file

- With the agent kit: `python kit/skills/o2a/scripts/check.py <file>` (needs `pip install jsonschema pyyaml`). It names the statement behind every problem it finds, and `--unchecked` lists the statements to check by reading.
- With LinkML: `pip install linkml`, then `linkml-validate -s formal/o2a.yaml -C OrganizationData <file>`.
- With SHACL: `pip install linkml pyshacl`, turn the file into RDF with `linkml-convert -s formal/o2a.yaml -C OrganizationData -t ttl -o file.ttl <file>`, then check it with `pyshacl -s formal/o2a.shacl.ttl -e formal/o2a.owl.ttl -i rdfs file.ttl`; `o2a.owl.ttl` gives the class hierarchy.

## Readings of the model

Where a statement leaves a detail unsaid and the model has to choose, the choice is written in the model and adds no rule to O2A:

- Fixed Allocation (10.12) charges its fixed amount to each consuming Node, as the other two payment models charge each consuming Node (10.10, 10.11).
- When a Bundle is offered to external Nodes, CA-GTMACC (3.8) applies to the owner of each component.
- What holds for a Unit Type none of whose stages CA-GTMACC lists, O2A does not say, and the model leaves it open.

## What the model does not check

- Sums and totals, such as the 10,000 basis points of a Revenue Split (14.5) or a P&L.
- Rules between different objects, for example that the seller of a Purchase owns the Offering (13.4). The class of the object a reference points to is checked, by SHACL and by the checker of the agent kit.
- The history of states and events over time, such as payments and routings: the model sees a picture of the data.
- Distinct elements in a list (12.5).
- The rules of the form "if ... then ..." are in the JSON Schema only: SHACL and OWL do not run them.
- A yes-or-no field is written only when it is true, such as `terminated` and `marked_required`, because the generated JSON Schema cannot require a value of true or false.
- Decimals become JSON numbers: software that handles amounts reads them as exact decimals. Default values, such as the allocation method of a Node (19.12), are applied by whoever reads the data.

## License

The same as the repository: the MIT License.
