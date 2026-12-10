# Map a software: how O2A maps onto a data model

The question is "if my software had to support O2A, how would your constructs map onto mine?". The software can be an ERP, a work-management tool, a platform built in-house, or an agent system. You compare its constructs with those of O2A, one by one, and say what the software would need to honor.

O2A does not prescribe a software architecture, API, storage engine or user interface (1.3). The mapping is about meaning: which object of the software holds which O2A concept, and whether it can respect the statements.

## What you start from

Ask for whatever describes the data of the software: a database schema, API documentation, object types and their fields, a board or workspace structure, an export. Ask also what the software is used for today; a partial mapping of the part in use is better than a complete mapping on paper.

## Steps

1. **List the constructs of the software:** objects, fields, states and their transitions, relations, events, permissions.
2. **Go through O2A in the order of the model,** whose classes are grouped by page in `model/o2a.yaml`: configuration, nodes, offerings, contracts, payments. Start with the minimum that everything else rests on:
   - the organization and its seven Configuration Artifacts with their states (3.1, 3.9);
   - Unit Types with their hierarchy permissions and Node archetype (5.1 to 5.15);
   - Nodes: Root, internal and external Nodes, the tree (4.1 to 4.16);
   - Offerings with their Offering Taxonomy Type and business equation (8.11, 8.12), and Billable Interface versions (section 9);
   - Contracts and their states (12.6 to 12.18), then the kinds the software needs: Purchases, Revenue Splits, Joint Ventures, Investments;
   - Wallets, payments and costs (sections 17 and 18), P&L (section 19), Cap Tables (section 20).
3. **Classify each O2A construct:**
   - **equivalent:** one construct of the software holds it, with the same meaning;
   - **partial:** a construct holds part of it; say which part is missing;
   - **missing:** nothing holds it;
   - **in conflict:** the software forbids what a statement requires, or allows what a statement forbids.
4. **Compare closed lists exactly.** States and kinds are closed lists in O2A: a Contract is Draft, Signed, Active or Terminated (12.6 to 12.9), and a Purchase is never Signed (12.12); an Offering is Draft, Active, Deprecated or Retired (10.23); there are seven Configuration Artifacts (3.1) and fourteen business equations (9.17). A software with other values is partial or in conflict, and the table says how its values translate.
5. **For each partial, missing or conflicting construct, list the statements** the software would need to honor. `model/o2a-map.json` says for each statement whether the formal model checks it (`coverage`, with the status `checked`, `rendered, not checked` or `outside the model`): those it checks can become automated tests.
6. **Propose a test:** export a sample of the software's data in the format of the model (see `examples/acme.yaml`) and run `python scripts/check.py export.yaml`. Every BREAKS names a statement the data, or the mapping, does not respect.
7. **Write the table** with `templates/mapping-table.md`.

## The answer

1. **In short:** how far the software already supports O2A, and the three or four gaps that matter most.
2. **The table,** construct by construct.
3. **What O2A says** for each gap, with the statements.
4. **What is the organization's choice:** for example, whether to model Unit Types as a field, a separate object or a template. O2A does not decide it.
5. **What needs to be clarified** about the software.

## Rules for this mode

- Map meaning, not names. A "project" in the software can be a Node, an Offering or a Contract, depending on what it does.
- Do not design the software. Say what it must hold and respect; how is the vendor's or the organization's choice.
- An O2A construct the organization will not use (for example Investments) can stay unmapped. Say so instead of marking it missing.
