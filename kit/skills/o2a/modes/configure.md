# Configure: which O2A configuration fits an organization

The question is "if I rethought my organization in O2A terms, which configuration should I use?". You propose the configuration and the first Nodes, write them in a file in the format of the formal model, check the file, and explain the proposal.

In O2A the configuration is what one organization decides about itself in the language of O2A, held in seven Configuration Artifacts (2.1 to 2.3, 3.1 to 3.8). O2A holds the rules; the organization holds the values. So most of what you propose is the organization's choice, and your answer must say which parts O2A requires and which parts it leaves open.

## What you start from

A Lens report (`lens.md`), a description of the organization, or both. If you have neither, ask for a description. If the description is thin, ask only the questions that change the configuration:

- What are the units, and which kinds of unit share the same rules?
- Which units contain other units?
- What does each kind of unit provide, and to whom: customers outside, other units, or everyone inside?
- Who are the customers, grouped as segments, and which needs do they have?
- Do units go through stages (pilot, growth, mature) that change what is expected of them?
- Which internal services are charged to the units that use them, and who pays?
- Who may sell outside the organization?

## The order of the work

Follow the order in which the artifacts unlock (3.14 to 3.20). An artifact is unlocked only when every artifact it depends on is Validated or Iterated.

1. **CA-CUSNED, Customers and Needs** (3.4, 3.27 to 3.33). Customer types are segments, not accounts (3.33). A Need may name the Customer type that has it (3.31). Depends on nothing.
2. **CA-UNITYP, Unit Types and Hierarchy** (3.2; 5.1 to 5.26). Depends on nothing.
   - A Unit Type is a category of Nodes with common rules (5.1). Name it after the kind of unit, even when today only one Node has it.
   - Each Unit Type states whether its Nodes may contain children and may have a parent (5.6, 5.7). These permissions decide the tree: a Node needs a parent whose Unit Type permits children, and a Unit Type that permits a parent (5.8 to 5.10). Root itself has no parent (4.11). Whether Root's Unit Type permits a parent is the organization's choice; if it permits none, no Node other than Root can have it, because every other internal Node has a Parent, explicit or Root by default (4.12, 5.9, 5.10).
   - Each Unit Type selects one Node archetype (5.12, 5.15). Only Container limits what Nodes may do: a Container Node owns no Offering (5.23 to 5.25).
   - Each Unit Type states whether its Nodes may provide shared services (10.3); a Node that provides a shared-service Offering needs a Unit Type that permits it (10.4).
3. **CA-UNILIF, Unit Lifecycle** (3.3, 3.21 to 3.26). Depends on CA-UNITYP. Writing it is optional (3.23). If you write it, give every Unit Type its stages (3.22). If you omit it, one implicit stage counts as its Validated state (3.24, 3.25). Write it when stages will drive P&L objectives or go-to-market access; otherwise propose to omit it, and say why.
4. **CA-OFFTAX, Offering Taxonomy Types** (3.5; 8.11 to 8.17; 9.55; 11.22). Depends on CA-CUSNED and CA-UNITYP. For each type: the Unit Types whose Nodes can sell it (8.13; Root's Unit Type need not be listed, so a type that only Root sells, such as a type of Bundles, can list none), an optional Offering Archetype (8.16; without one, all fourteen equations are admissible, 8.17), a default business equation within the admissible set (9.55), and the connections its Offerings admit (11.22). The fourteen equations are in section 9, from 9.17.
5. **CA-PLMGMT, P&L Management** (3.6; 19.29 to 19.34). Depends on the effective CA-UNILIF basis. P&L objectives, if any: one target margin, gross or net, per Unit Type and stage. An absent objective is not an objective of zero (19.33).
6. **CA-SHRSVC, Shared Services** (3.7, 3.37). Depends on CA-PLMGMT. Needed only if there are shared-service Offerings, so propose it together with them (step 9). It holds the payment parameter defaults (3.7): write them in `shared_service_defaults` of the artifact. A default never chooses a payment model (10.15). An Offering that omits a parameter takes its default, and one that states it overrides the default; with no default, the Offering must state it (10.16). The payment model and the payer of each consuming Node, the Node, its Parent or Root, are written on each shared-service Offering (10.9, 10.17). With Fixed Allocation the formal model charges the fixed amount to each consuming Node, its reading of 10.12.
7. **CA-GTMACC, Go-to-Market Access** (3.8, 3.38). Depends on CA-CUSNED, CA-UNITYP and the effective CA-UNILIF basis. Needed where access to external buyers needs governance: which Unit Types may offer to external Nodes, at which stages. In the file, list the stages at which offering is permitted, and only those the person decided. What holds for a Unit Type none of whose stages is listed, O2A does not say (3.8): say so in the answer and ask the person. When Root sells a Bundle to external Nodes, the formal model reads CA-GTMACC as applying to the owner of each component, so the stages of the Units whose Offerings go into such Bundles count too. When the person has not decided for some Unit Types, either leave CA-GTMACC out until they decide, if external sales need no governance yet (3.38), or write it and put a comment `# to clarify:` next to the list for each undecided Unit Type, and the question in "to clarify".
8. **The Nodes.** Root (4.6 to 4.12), the internal Nodes with their Unit Type, stage and Parent (5.2, 7.5; a Node with no Parent is a direct child of Root, 4.12), and the main external Nodes with their Customer type (6.4, 6.5).
9. **The first Offerings.** Shared-service Offerings, if the organization has internal services charged to the units that use them: they are what CA-SHRSVC is required for (3.37). Ordinary Offerings, if the person wants them, with their type and business equation (8.12) and an owner whose Unit Type is listed by that type (8.13; Root's Unit Type need not be listed, so Root can own an Offering of any type). A Bundle names no owner Node: it belongs to the organization (11.29). An Offering is created in Draft (10.24).

The minimally required basis is CA-CUSNED, CA-UNITYP, CA-OFFTAX and CA-PLMGMT (3.34). The organization is operational only when all four are Validated or Iterated (3.35).

## Write the file

Copy `templates/configuration.yaml` and fill it in. `examples/acme.yaml` is a complete example of the same format. Then run:

```
python scripts/check.py proposal.yaml --unchecked 3,4,5,6,7,8
```

Run it from the skill folder (`kit/skills/o2a` in the release repository); all paths in this file start there. Add to `--unchecked` the other sections you touched: 9 and 11 if you wrote Offerings, 10 for shared services, 19 for P&L objectives.

- **BREAKS:** fix the proposal, or tell the person why the statement and the situation disagree.
- **LOCKED:** an artifact whose dependencies are not yet Validated or Iterated. In a proposal this usually means an order of confirmation to explain.
- **REFERENCE:** a name that points to nothing in the file. Add the object.
- **CHECK:** something the statements suggest without saying it outright. Read the statements named and decide.
- **ID:** two objects share one identifier. Give each its own.
- Then read the statements the tool lists as unchecked for the sections you touched, and check the proposal against them by reading.

Write every artifact with the state it will have once the organization confirms it, usually Validated, and say so at the top of the file and in the answer: `check.py` then checks the configuration as it will be once confirmed, not as it is today. You never confirm an artifact for the organization: the person does.

If you propose to omit CA-UNILIF, the formal model still asks every Node for a stage. Give each Unit Type one stage named "Implicit", leave CA-UNILIF out of the artifacts, and say in the answer that these stand for the one implicit stage of 3.24. The limit is in the formal model: O2A itself asks for one implicit stage.

## The answer

1. **The proposal,** in a few lines: the Unit Types and the tree, the stages, the Offering Taxonomy Types, the shared services, who may sell outside.
2. **What O2A says,** with the statements: what the proposal must respect, such as the order, the basis and the hierarchy permissions.
3. **What is the organization's choice:** every name, the number of Unit Types, whether to write CA-UNILIF, the default equations, the targets. Where you chose between real alternatives, say what the alternative was and why you chose.
4. **What needs to be clarified,** as short questions.
5. **The order of confirmation:** CA-CUSNED and CA-UNITYP first; then CA-UNILIF and CA-OFFTAX; then CA-PLMGMT and, if needed, CA-GTMACC; then CA-SHRSVC.
6. **The file and the result of `check.py`,** including what it cannot check.

## Rules for this mode

- A Unit Type is a category; do not create one per unit unless the units truly follow different rules.
- Keep the configuration minimal: an artifact the organization does not need yet, such as CA-GTMACC without external sales to govern, can wait. Say so.
- Values that the person did not give and that you chose, mark in the file with a comment `# chosen: ...` and list them in the answer.
