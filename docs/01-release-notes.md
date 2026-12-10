# Release notes

**O2A 1.0 · 10 December 2026**

O2A 1.0 states the Open Organization Alliance standard as 503 ratified statements, the Fundamentals. This page says what the release contains and how its statements are numbered.

## What the release contains

The ratified statements are O2A. Ten of them sit in two of the introductions, and all the others in five pages:

- [Configuration](06-configuration.md)
- [Nodes](07-nodes.md)
- [Offerings & Composition](08-offerings-and-composition.md)
- [Contracts](09-contracts.md)
- [Payments, equity and results](10-payments-equity-and-results.md)

Three pages introduce the standard: [What is O2A](03-what-is-o2a.md), [Getting Started with O2A](04-getting-started-with-o2a.md) and [Language, configuration, implementation](05-language-configuration-implementation.md). What is O2A holds the statements on what O2A is and what it leaves open. Language, configuration, implementation holds those on configuration and on authored, recorded and derived values.

Each statement describes something that must give the same result in any software. How software records and processes information, for example billing calendars, rounding, corrections and the closing of a month, is left to each implementation.

The other texts help to read the statements and add no rules. They are the introductions of the pages, 99 examples drawn from one invented company, 108 figures, the [Glossary](14-glossary.md) with 215 terms, and the [Actions](11-actions.md) page, where the same statements are arranged by what can be done. [The example company](12-the-example-company.md) presents the company that the examples use, and [How to read the figures](13-how-to-read-the-figures.md) explains the marks of the figures.

Two companions come with the release, in its repository on GitHub. The guide for agents, AGENTS.md, tells an agent how to help a person or an organization with O2A and cites the statements by number; Claude users can install it as a skill. The formal model renders O2A in LinkML, with JSON Schema, SHACL and OWL generated from it. Both are non-normative: where they and a statement disagree, the statement wins. [O2A for agents](15-o2a-for-agents.md) and [Formal model](16-formal-model.md) say how to use them.

## How the statements are numbered

Each statement carries a number in two parts: the number of its section, then its place in the section. The sections are numbered in the order of the pages, from 1 in What is O2A to 20 at the end of Payments, equity and results. For example, section 4 is The organization on the page Nodes, and 4.1 is its first statement.
