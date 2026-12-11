# O2A 1.0 · 10 December 2026

O2A (Open Organization Alliance) is the open standard for company world models, maintained by Boundaryless. This release states the standard as 503 ratified statements, with introductions, examples, figures and a glossary that help to read them.

Every statement carries its number: the section first, then its place in the section. The [Release notes](docs/01-release-notes.md) tell what the release contains.

## What this repository holds

- [docs](docs/README.md): the pages of the release, with their examples and figures.
- [statements.json](statements.json): the 503 ratified statements, in the order of the pages.
- [LICENSE](LICENSE) and the [License page](docs/02-license.md): the license of O2A and how to cite it.
- [AGENTS.md](AGENTS.md) and [kit](kit/README.md): the guide for agents, also a skill for Claude.
- [formal](formal/README.md): the formal model of O2A, non-normative.

## Where to start

The introductions come first: [What is O2A](docs/03-what-is-o2a.md), [Getting Started with O2A](docs/04-getting-started-with-o2a.md) and [Language, configuration, implementation](docs/05-language-configuration-implementation.md).

The statements are O2A. Ten of them sit in two introductions: What is O2A says what O2A is and what it leaves open, and Language, configuration, implementation says what configuration is and how a value is authored, recorded or derived. All the others sit in the five pages of the Fundamentals: [Configuration](docs/06-configuration.md), [Nodes](docs/07-nodes.md), [Offerings & Composition](docs/08-offerings-and-composition.md), [Contracts](docs/09-contracts.md) and [Payments, equity and results](docs/10-payments-equity-and-results.md).

The reading aids add no rules. [Actions](docs/11-actions.md) arranges the same statements by what can be done. [The example company](docs/12-the-example-company.md) presents the company that the examples use. [How to read the figures](docs/13-how-to-read-the-figures.md) explains the marks of the figures. The [Glossary](docs/14-glossary.md) gives the terms, each with the statements it rests on.

## For agents and software

[AGENTS.md](AGENTS.md) tells an agent how to help a person or an organization with O2A: to understand it, to read their own documents through it, to design their configuration, to map their software onto it, and to do the things it governs. It works for any agent that reads files, and Claude users can install the same instructions as a skill, from [kit/skills/o2a](kit/skills/o2a/SKILL.md).

**Install the skill:** download [o2a-skill.zip](https://github.com/Boundaryless-io/o2a-releases/raw/main/kit/o2a-skill.zip), then unpack it into `~/.claude/skills/` for Claude Code, or upload it under Customize, then Skills, in Claude on the web, on the desktop or on the phone. [How to use it](kit/README.md#how-to-use-it) gives the commands.

The [formal model](formal/README.md) renders O2A in LinkML, with JSON Schema, SHACL and OWL generated from it, and the guide uses it to check a file and name the statements the file breaks. It is non-normative: where the model and a statement disagree, the statement wins.

The pages [O2A for agents](docs/15-o2a-for-agents.md) and [Formal model](docs/16-formal-model.md) say how to get the guide, how we suggest you use it, and who each format of the model is for.

## The statements file

`statements.json` lists the statements in the order in which the pages present them. Each entry gives:

- `n`: the number of the statement: the number of its section, then its place in the section.
- `text`: the ratified text.
- `page`, `section` and `block`: where the statement sits in the pages.
- `link`: the same place in this repository.

The sections are numbered in the order of the pages, from 1 in What is O2A to 20 at the end of Payments, equity and results. The file lists them under `sections`, each with its page, its title and the number of its statements.

## Changes

This repository changes together with the release. Each change is a commit, so the history shows what changed and when.
