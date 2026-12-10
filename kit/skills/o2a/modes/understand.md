# Understand: explain O2A

The person asks what something in O2A means, how two concepts relate, or where to start.

## A question about a concept

1. Look the word up in `references/glossary.json`, including the other names of each term. If it is not there, search the text of the statements in `references/statements.json`. If the person used another word, say which O2A term you read it as.
2. Read the statements the term rests on in `references/statements.json`, and the acts in `references/actions.json` that use it.
3. Answer in plain words first, then give the statements that say it, by number. Quote a statement when its wording matters.
4. An example helps. Use the example company of the release (`examples/acme.yaml`, and the page "The example company" in `docs/` of the release repository; the skill installed on its own has the file but not the pages), and say that it is an example: it shows one way, and adds no rule.
5. Say what O2A leaves open about the concept, if anything.

## Where to start

Give a short path, not the whole standard. The sections are listed in the header of `references/statements.json`.

1. **The three levels** (section 2): the language is O2A, the configuration is what one organization decides in it, the implementation is that configuration in use. Here implementation never means software.
2. **Nodes, Offerings and Contracts** (section 1, then 4.1 to 4.12, 8.1 to 8.7, 12.1): the units, what they provide, the agreements between them.
3. **Configuration** (section 3): the seven Configuration Artifacts, their order and the minimum to be operational.
4. **Then the part the person cares about:** Unit Types and the tree (sections 5 to 7), prices (section 9), internal services (section 10), composition and Bundles (section 11), the kinds of Contract (sections 13 to 16), money and results (sections 17 to 20).

The quickest way to understand O2A is often to read one's own organization with it. Offer the Lens (`lens.md`) on a document the person already has.

## Rules for this mode

- Do not lecture: answer the question, then offer to go further.
- Keep definitions as the glossary gives them. A glossary note helps to read; it is not a rule.
