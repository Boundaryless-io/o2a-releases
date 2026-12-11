# O2A for agents

**O2A 1.0 · 10 December 2026**

The release comes with a guide for agents. Give it to your agent and ask in plain words: it reads your documents through O2A, proposes the configuration that fits your organization, maps the standard onto your software, and cites the statements by number. This page says how to get the guide and how we suggest you use it.

## What you get

The guide is in the [repository of the release](https://github.com/Boundaryless-io/o2a-releases) on GitHub, in two forms that hold the same instructions:

- [`AGENTS.md`](https://github.com/Boundaryless-io/o2a-releases/blob/main/AGENTS.md), at the root, for any agent that reads files;
- the skill `o2a`, in [`kit/skills/o2a`](https://github.com/Boundaryless-io/o2a-releases/tree/main/kit/skills/o2a), for Claude and for the other agents that read the open Agent Skills format.

With the instructions come the 503 statements, the 73 acts of the [Actions](11-actions.md) page and the 215 terms of the [Glossary](14-glossary.md) as data, the [formal model](16-formal-model.md), the example company as a complete configuration file, and a tool that checks a file.

## Get it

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

## Five modes

Ask in your own words. The agent picks one of five modes and tells you which.

| Mode | Ask your agent to | You get |
|---|---|---|
| **Understand** | explain a concept, or say where to start | a plain answer and the statements behind it |
| **Lens** | read your org chart, service catalog or price list through O2A | each element read in O2A terms, the ambiguities and the gaps |
| **Configure** | propose the configuration that fits your organization | a configuration file, checked, with your choices marked |
| **Map a software** | compare the data model of your software with O2A | a table: equivalent, partial, missing or in conflict |
| **Act** | check an action, such as signing a Revenue Split | the statements that govern it, one by one |

Requests you can copy:

| Mode | Request |
|---|---|
| Understand | "What is a Bundle in O2A, and how does it differ from an ordinary Offering?" |
| Lens | "Here are our org chart and our service catalog. Read them through O2A." |
| Configure | "From this report, propose the O2A configuration that fits us." |
| Map a software | "Here is the schema of our ERP. How does O2A map onto it?" |
| Act | "We want to make this Offering Active. May we?" |

## The path we suggest

1. **Start with Lens,** on two or three documents you already have: an org chart, a service catalog, a price list, a budget, an agreement between units. You get a report: each element in your words, the O2A term it reads as, the statements, and whether the reading is clear, ambiguous or outside O2A. Lens describes your organization as it is and proposes no change.
2. **Take the report to Configure.** The agent proposes the configuration: the seven Configuration Artifacts, the first Nodes and the first Offerings. It writes them in a file, checks the file, and tells you which parts O2A requires and which parts are your choice. You confirm the configuration; the agent never confirms it for you.
3. **Check the file** whenever you change it.
4. **Add Map a software** if you build or buy software for it. The agent compares the data model of the software with the constructs of O2A, one by one, and lists the statements the software would need to honor.
5. **Use Act** when a decision comes up. The agent finds the act and goes through its statements one by one.

Understand is there at any time, for a concept or to know where to start.

## What the agent always does

- It separates three things: what O2A says, with the number of each statement; what is your choice, because O2A leaves it open; and what needs to be clarified with you.
- It cites every statement it relies on by its number, and names the release.
- It adds no rule. An example, a figure, a glossary note, an act or the formal model is never a rule.
- It quotes a statement exactly when the wording matters, so that no statement gets stronger or weaker.
- It uses the terms of the Glossary, and tells you which O2A term it read your word as.
- It leaves conflicts open. When two statements seem to disagree, or a statement disagrees with your data, it reports it.
- It says where O2A stops: when no statement covers your question, and when O2A leaves the matter to each implementation.
- It treats the formal model as non-normative: where the model and a statement disagree, the statement wins.

## Check a file

The tool `check.py`, in the skill, reads a file that describes an organization in the format of the formal model and names the statement behind each problem it finds. It needs Python and two libraries:

```
pip install jsonschema pyyaml
python kit/skills/o2a/scripts/check.py your-file.yaml
```

A file describes an organization at one moment. Statements about the order of events, history, who decided, sums and definitions need more than that, so the agent checks them by reading: `check.py --unchecked` lists them, and the page [Formal model](16-formal-model.md#what-it-checks-and-what-it-leaves-to-reading) gives an example of each. The example company of the release, `kit/skills/o2a/examples/acme.yaml`, is a complete file to start from.

## When a new release comes out

The guide is generated from the release it sits in, and it names that release in its answers. To move to a new release, replace the folder of the skill, or upload the new zip.

The guide and the formal model add no rules. The statements are O2A.
