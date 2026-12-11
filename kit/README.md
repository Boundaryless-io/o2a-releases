# The O2A kit for agents

O2A 1.0 · 10 December 2026

The kit lets an agent help a person or an organization adopt O2A. It works in five modes:

- **Understand:** explains a concept, with the statements that say it, or suggests where to start.
- **Lens:** reads documents an organization already has, such as org charts, service catalogs, price lists, budgets and agreements, and says how each element reads in O2A, what is ambiguous and what is missing.
- **Configure:** proposes the O2A configuration that fits an organization, writes it in the format of the formal model and checks it.
- **Map a software:** compares the data model of a software with the constructs of O2A, one by one, and lists the statements the software would need to honor.
- **Act:** helps to do something that O2A governs, checking the statements of the act one by one.

In every mode the agent separates what O2A says, with the statements by number, from what the organization chooses, and from what needs to be clarified. The kit is generated from the release in this repository and changes with it.

## What is in it

| File | What it holds |
|---|---|
| `../AGENTS.md` | the instructions, for any agent that reads files |
| `skills/o2a/SKILL.md` | the same instructions as a skill for Claude |
| `skills/o2a/modes/` | one file per mode |
| `skills/o2a/references/` | the 503 statements, the 73 acts and the 215 glossary terms, in JSON |
| `skills/o2a/model/` | the formal model, non-normative: LinkML source, JSON Schema, and a map from classes and fields to statements |
| `skills/o2a/examples/acme.yaml` | the example company of the release, as a complete configuration in the format of the model |
| `skills/o2a/templates/` | the Lens report, the configuration file and the mapping table |
| `skills/o2a/scripts/check.py` | checks a file in the format of the model and cites the statements it breaks |
| `o2a-skill.zip` | the skill as one file, to upload in Claude |

## How to use it

- **Claude Code:** download the skill and unpack it into `~/.claude/skills/`, to have it in every project, or into `.claude/skills/` of one project. On macOS and Linux:

  ```
  curl -L -o o2a-skill.zip https://github.com/Boundaryless-io/o2a-releases/raw/main/kit/o2a-skill.zip
  mkdir -p ~/.claude/skills && unzip -o o2a-skill.zip -d ~/.claude/skills/
  ```

  On Windows, in PowerShell:

  ```
  curl.exe -L -o o2a-skill.zip https://github.com/Boundaryless-io/o2a-releases/raw/main/kit/o2a-skill.zip
  Expand-Archive o2a-skill.zip -DestinationPath $HOME\.claude\skills -Force
  ```

  If you have cloned the repository, copy the folder `kit/skills/o2a` instead. Claude uses the skill when you ask about O2A, and you can call it with `/o2a`.
- **Claude on the web, on the desktop or on the phone:** download [o2a-skill.zip](https://github.com/Boundaryless-io/o2a-releases/raw/main/kit/o2a-skill.zip) and upload it as a skill, under Customize, then Skills. Code execution must be on.
- **Another agent that reads skills:** the skill follows the open [Agent Skills](https://agentskills.io) format, which other agents read too, such as Codex and GitHub Copilot in VS Code. Copy the folder `kit/skills/o2a` into the skills folder your agent reads.
- **Any other agent:** have it read `AGENTS.md` at the root of the repository. Many coding agents read it on their own when they work in the folder.
- **To check a configuration:** `pip install jsonschema pyyaml`, then, from the root of the repository, `python kit/skills/o2a/scripts/check.py <file>`.

The page [O2A for agents](../docs/15-o2a-for-agents.md) says the same, with requests you can copy and the path we suggest.

## Rules the kit keeps

- The ratified statements are O2A. The acts, the glossary, the formal model, the examples and the figures help to read them and add no rules.
- Every answer cites the statements it relies on, with the version.
- When O2A says nothing, or leaves a matter to each implementation, the agent says so.

## The formal model is non-normative

It renders 263 of the statements as classes, fields and rules that a file can be checked against, and `check.py` adds checks between objects for 23 more. The remaining statements describe events over time, sums, history, definitions and permissions, and the agent checks them by reading: `check.py --unchecked` lists them. Where the model and a statement disagree, the statement wins.
