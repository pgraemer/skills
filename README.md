# skills

My skills and instructions for AI coding tools. This repository is a
[Spellbook](https://github.com/graemer-org/spellbook) registry: subscribe to
it, and they are copied to where Claude Code, GitHub Copilot, Cursor, Codex
and Gemini CLI read them.

## Skills

All skills are in the group `global`.

| Skill | What it does |
|---|---|
| `grill-me`, `grilling` | Interviews you about a plan or design until every branch of the decision tree is resolved. Imported from [mattpocock/skills](https://github.com/mattpocock/skills), see `registry.toml`. |
| `security-audit` | Security guidance and vulnerability review for codebases, APIs, services, CLI tools and libraries, up to a full audit with a report. Imported from [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill), see `registry.toml`. |
| `agent-browser` | Lets the agent drive a browser through the `agent-browser` CLI: open pages, fill forms, click, take screenshots, test web apps. Needs the CLI (`npm i -g agent-browser && agent-browser install`). Imported from [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser), see `registry.toml`. |
| `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`, `ponytail-help`, `ponytail-gain` | Lazy senior dev mode: the smallest change that fully solves a task, with reviews and audits in the same spirit. Its session hooks are not imported, so the mode is not on from the start of every session; say `/ponytail` to turn it on. Imported from [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), see `registry.toml`. |
| `gh-stack` | Creates and maintains stacked pull requests with GitHub's `gh stack` CLI. Needs the extension (`gh extension install github/gh-stack`). Imported from [github/gh-stack](https://github.com/github/gh-stack), see `registry.toml`. |
| [`live-demo-talk`](misc/live-demo-talk/SKILL.md) | Builds a talk with a live demo: a deck of statement slides, a speaker view that paces you (pauses, questions, a remote pointer), a small status server, and a prompt for an agent that runs the demo unattended and reports its progress onto the slides. |
| [`friction-driven-development`](misc/friction-driven-development/SKILL.md) | Lets someone without inside knowledge try a real task through one surface of a product, and fixes what gets in their way: each friction point is verified, fixed with the smallest change and confirmed by another attempt. |

## Instructions

Standing guidance that always applies. Each is a Markdown file in
`instructions/`. The group says where it is installed (see Subscribe).

| Instruction | Group | What it covers |
|---|---|---|
| [`collaboration`](instructions/collaboration.md) | global | A question gets an answer, not an action; larger changes are proposed before they are made. |
| [`planning`](instructions/planning.md) | global | Plans features as process steps that each work end to end, and flags a split into backend and frontend. |
| [`architecture`](instructions/architecture.md) | global | Patterns that apply when their trigger shows up: idempotency, side effects at the edges, validation at trust boundaries, timeouts, consistency, concurrency, compatible changes. |
| [`coding`](instructions/coding.md) | global | The agent owns the code it writes, plus comments, TypeScript, testing and verification. |
| [`writing`](instructions/writing.md) | global | Prose style, commits, pull requests and tickets. |
| [`jira`](instructions/jira.md) | work | Keeps a named Jira ticket in step with the work: in progress and active sprint at the start, in test while testing, waiting for the pull request once it is open. |
| [`pull-request-size`](instructions/pull-request-size.md) | work | Flags a change that grows past about 400 lines, proposes a split into a stack of pull requests, and builds it with `gh stack` once you agree. |

## Subscribe

Everything is sorted into three groups:

| Group | Contains |
|---|---|
| `global` | All skills, and the `collaboration`, `planning`, `architecture`, `coding` and `writing` instructions |
| `private` | `global` alone. What you get when you choose no group. |
| `work` | `global` plus the `jira` and `pull-request-size` instructions |

```sh
spellbook init
spellbook registry add pgraemer https://github.com/pgraemer/skills.git                # private
spellbook registry add pgraemer https://github.com/pgraemer/skills.git --group work   # at work
```

To switch an existing subscription:

```sh
spellbook group join pgraemer work
spellbook group leave pgraemer work
```

A group applies to the whole subscription, so at home level to every
repository on the machine. With work and private repositories on one
machine, subscribe at home without a group and add only the work
instructions to each work repository, so nothing is installed twice:

```sh
spellbook init --project
spellbook registry add pgraemer https://github.com/pgraemer/skills.git --project \
  --group work --only instructions --instruction jira --instruction pull-request-size
```

This writes `spellbook.toml` and the two rule files into the repository.

Only some of it:

```sh
spellbook registry add pgraemer https://github.com/pgraemer/skills.git --skill grill-me
spellbook registry add pgraemer https://github.com/pgraemer/skills.git --instruction coding --instruction writing
```

In a project instead of the home directory, so the files are committed
with the repository, add `--project` to both commands.

`spellbook sync` fetches newer versions later.

## Adding a skill

A skill is a directory with a `SKILL.md` whose frontmatter has a `name` and
a `description`. Spellbook finds it anywhere in the repository, so the
folder it lives in (`misc/` today) is only for order. The `name` must be
unique in the repository.

To propose a skill from a project where it was written:

```sh
spellbook push .claude/skills/my-skill --to pgraemer
```

`registry.toml` holds the groups and the imports from other repositories.
A new skill or instruction is only installed once a group lists it, so add
it to `global`, `work` or `private` there.

Every import is pinned to a commit. Once a day the
[Imports workflow](.github/workflows/imports.yml) runs
`spellbook registry imports --update` and opens a pull request when an
imported repository changed one of the skills taken from it. To look by
hand:

```sh
spellbook registry imports            # which pins are behind
spellbook registry imports --update   # move them in registry.toml
```
