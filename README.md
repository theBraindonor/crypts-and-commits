<p align="center">
  <img src="docs/images/banner-xlarge.png" alt="Crypts and Commits" width="800">
</p>

# Crypts and Commits

Crypts and Commits ("CAC") is a Coding Assistant Continuity Framework. It uses
a tabletop-gaming metaphor to describe collaboration between a developer and
an AI coding assistant: the developer plays Game Master, establishing
context, making decisions, and retaining final authority over the session;
the assistant plays through that context to get work done. The `cac` CLI and
its `cac-mcp` MCP server are how an assistant records project context and
tracks its own work across sessions, so continuity survives context resets
and session boundaries instead of being rebuilt from scratch every time.

This repository is the development workspace for the project — and, per the
[Repository layout](#repository-layout) below, its own live proving ground.

## Why Crypts and Commits

Two problems drove this project.

The first is context loss between sessions — not for a single developer, but
for a team. Individual coding harnesses have started addressing memory within
one developer's own sessions (compaction, recall, that kind of thing), but
none of that holds once more than one person, and often more than one tool,
is involved. Each developer ends up building their own private convention for
how they work with their assistant, and those conventions drift apart from
each other's — the same failure mode as any team with weak communication,
just sharper, because now the team member losing the thread every session is
the AI itself. The common workaround — stuffing more and more into a single
session's context window — doesn't fix that. It just defers the same reset to
a later, larger session, with a bigger blast radius when it finally happens.

The second is that betting a team's entire workflow on one coding assistant is
a real, present risk, not a hypothetical one. Anyone building with these tools
over the past year has likely already lived through an outage, a usage cap, or
a sudden change in pricing or capability from a vendor they depend on. A
framework that only works with a single assistant doesn't remove that bus
factor — it just relocates it.

Crypts and Commits addresses both by moving context and work history out of
any one session, and any one assistant, and into the repository itself.
`.sourcebook/` is a small, versioned domain model — World, Lore, Regions,
Bosses, Campaigns, and Encounters — that lives alongside your code, is committed the
same way your code is, and is driven through a shared `cac` CLI and MCP server
that any compliant coding assistant can use. An Encounter isn't a chat
transcript; it's a structured, reviewed unit of work — Requirements, Rationale,
Plan, and Verification — that survives the session that produced it and can be
picked up by a different developer, on a different assistant, without either of
them starting from zero.

The result is meant to feel less like a framework you have to remember to use
and more like a shared memory your team and its assistants already have. You —
the Game Master — still make every real decision: what gets built, when a plan
is reviewed, when it's approved to run, when it's actually done. The assistant
does the work. `.sourcebook/` is what makes sure neither of you has to keep
re-explaining yourselves to the other, or to whoever picks this up next.

## Documentation

- **[Quickstart](docs/QUICKSTART.md)** — adopting CAC in your own project:
  install the package (uv recommended), bootstrap `.sourcebook/`, and hand off
  to your agent.
- **[Planning Workflow](packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md)**
  — goals, readiness, roadmap adoption, static context, triage and archival.
  Retrieve via `docs_get("planning-workflow")` / `cac docs get planning-workflow`.
- **[Development Workflow](packages/crypts-and-commits/src/cac/core/templates/docs/development-workflow.md)**
  — campaign selection, registration, encounters, review gates and execution.
  Retrieve via `docs_get("development-workflow")` / `cac docs get development-workflow`.
- **[Workflow Index](packages/crypts-and-commits/src/cac/core/templates/docs/workflow.md)**
  — a short task router, available via `docs_get("workflow")` / `cac docs get workflow`.
- **[Tool Reference](packages/crypts-and-commits/src/cac/core/templates/docs/tool-reference.md)**
  — the paired contract reference: MCP tool and CLI command arguments, result
  shapes, errors, response budgets and continuation. Retrieve via
  `docs_get("tool-reference")` / `cac docs get tool-reference`.
- **[Sourcebook Migration Guide](packages/crypts-and-commits/src/cac/core/templates/docs/migration-guide.md)**
  — library upgrades, workflow adoption and targeted local instruction updates,
  separate from carrying records across schema versions. Also covers bootstrap,
  the MCP launcher setting and the Codex patch guard.
  Retrievable the same way, via `docs_get("migration-guide")` /
  `cac docs get migration-guide`.
- **[Branching Guide](packages/crypts-and-commits/src/cac/core/templates/docs/branching-guide.md)**
  — planning, assignment and execution branches, number/collision checks and
  integration examples. Retrieve via `docs_get("branching-guide")` /
  `cac docs get branching-guide`.
- **[Changelog](docs/CHANGELOG.md)** — notable changes, by release.

## Agent skills

CAC packages four skills for Claude and Codex: **world-manager** for static
context, lore and wanderer definitions, **world-planner** for goals, roadmap adoption, and rumor
and ruling triage, **campaign-manager** for tactical selection, reviewed
execution and ruling capture, and **wanderer** for setting up and running
wanderers in their own worktrees. Their procedures follow the planning and
development workflow guides and the wanderer guide. After upgrading,
the developer redeploys framework-owned skills with `cac bootstrap init`;
authoring templates does not update deployed copies or local agent instructions.

## CLI bodies from files

Every CLI command that accepts `--body/-b` also accepts `--body-file PATH`.
For example, prepare a UTF-8 markdown file named `notes/campaign plan.md`, then
create a draft campaign with:

```shell
cac campaign create opening-gambit --body-file "notes/campaign plan.md"
```

CAC reads the input file and performs the managed write through its normal
API; the input file is left unchanged. Use either `--body` or `--body-file`,
never both. If neither is supplied, the existing editor flow applies. Empty
files count as explicit empty bodies. Required summaries and lifecycle guards
still apply. In this development workspace, prefix the command with `uv run`.
MCP operations continue to accept body text directly.

## Domain model & personas

Borrowing a tabletop metaphor here isn't decoration — a ruleset like this
gives collaboration structure a vocabulary that's already precise and
already shared. "Game Master" unambiguously means final authority rests with
a human, not the assistant. An "Encounter" is a bounded unit of work with a
beginning and an end, not an open-ended chat. A "Campaign" is understood to
outlive any single session. Coding assistants are trained on a large body of
text that already uses these words this way, so the metaphor doubles as a
low-ambiguity interface between a developer's intent and a model's behavior
— fewer bespoke conventions to define and re-explain per project, and less
room for a session to quietly redefine its own scope or authority as it goes.

`.sourcebook/` content is organized around seven object types, plus the two
people/agents that drive them:

- **World** — a project-level summary, read first to prime context.
- **Lore** — a standard, convention, or best practice used to review an
  encounter's plan before work starts. Lore assigned to the world is global;
  lore assigned to a region only applies within that region.
- **Region** — a documented path within the repository (e.g. frontend vs.
  backend) that carries its own conventions and lore.
- **Boss** — a project goal refined before tactical campaign selection, with
  readiness, prerequisites and optional roadmap provenance.
- **Campaign** — a long-running initiative, analogous to a Jira Epic,
  expected to span many encounters before it's done. A campaign pursues
  zero, one or many bosses.
- **Rumors** — numbered backlog notes (`r001-...`): "we think X should be
  done", captured from anywhere, on any branch, with a free-text origin.
  Planning triages them, either promoting a rumor to a boss or dismissing
  it with a reason. Rumors are never deleted.
- **Rulings** — ADR-style records of decisions the Game Master confirmed
  during an open campaign, such as an answered open question or the reason
  for overriding a reviewer's rejection. Named after the campaign and
  encounter where the decision was made (`cNNN-eNNN-slug`, or `e000` for a
  campaign-level decision). Planning reviews them in hindsight, either
  canonizing a ruling into the world's lore, a region or the world summary,
  or noting why it needs none,
  then archives it. Rulings are never deleted.
- **Encounter** — a concrete unit of work within a campaign: either a plan
  the agent is expected to execute (`scripted`, with Requirements,
  Rationale, Plan, and Verification sections) or a record of manual work
  already done outside that flow (`unscripted`, Requirements and Rationale
  only). Both kinds move through a code-enforced `draft` → `reviewed` →
  `open` → `completed` lifecycle (or `abandoned` at any point before that).
- **AI Assistant** — the coding assistant driving `.sourcebook/` through the
  `crypts-and-commits` MCP server (or the `cac` CLI as a fallback): reading
  world/lore/region context before acting, and drafting, executing, and
  recording encounters as work happens.
- **User (Game Master)** — the developer. Establishes context, makes the
  judgment calls the assistant can't make for itself, and holds final
  authority: approving an encounter's move into review, its move into
  `open`, and its move into `completed`.

Bosses, campaigns, encounters and rumors use numbered names (`b001-...`,
`c001-...`, `e001-...`, `r001-...`), and any existing record can be referred
to by a short ref: `bNNN`, `cNNN`, `rNNN`, or `cNNN/eNNN`. Rulings have no
number of their own and always use their full name.

### How work flows

1. Capture ideas as rumors whenever they come up, on any branch.
2. On the planning branch, triage rumors and capture goals as bosses. A
   rumor worth acting on is promoted to a boss; the rest are dismissed.
   Refine bosses until they're ready.
3. Select one or more ready bosses into a draft campaign. Once the campaign
   opens, its membership can only grow, by adopting more ready bosses.
4. Open the campaign on its own execution branch.
5. Carry the work out as encounters, each reviewed against lore and approved
   before it runs and before it's marked complete. Record each decision the
   Game Master confirms along the way as a ruling.
6. Complete the campaign, vanquishing the bosses it selected.
7. Back on the planning branch, triage the campaign's recorded rulings:
   canonize the ones that should become lore, region or world context, note
   the rest, and archive them.

The planning, assignment and execution branch workflow behind these steps is
skill guidance: the endpoints themselves are branch-agnostic and never create
or switch branches. See the [Branching Guide](packages/crypts-and-commits/src/cac/core/templates/docs/branching-guide.md)
for worked examples.

See the [Planning Workflow](packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md)
and [Development Workflow](packages/crypts-and-commits/src/cac/core/templates/docs/development-workflow.md)
for structural and procedural detail.

## Repository layout

This is a [uv workspace](https://docs.astral.sh/uv/concepts/projects/workspaces/)
(`[tool.uv.workspace]` in the root `pyproject.toml`) containing independent
packages:

- **[`packages/crypts-and-commits`](packages/crypts-and-commits)** — the core
  framework: the `cac` Python package, its `cac` console script, and the
  `crypts-and-commits` MCP server. This is the project's actual deliverable.
  ([package README](packages/crypts-and-commits/README.md))
- **[`packages/demo-api`](packages/demo-api)** — a demonstration FastAPI
  backend used for development testing within the project (not a
  distributable library). ([package README](packages/demo-api/README.md))
- **[`packages/demo-ui`](packages/demo-ui)** — a demonstration React/Vite
  frontend exercising `demo-api`.
  ([package README](packages/demo-ui/README.md))

The `demo-api`/`demo-ui` pair forms a standalone, read-only Q&A application:
a browser hitting a running server, independent of any coding-assistant
harness, that answers questions with retrieval grounded in this repository's
own indexed sourcebook content and packaged docs — not by re-parsing
markdown directly. It exists to demonstrate `cac` operating alongside
non-`cac` application code in the same repository.

Beyond hosting that demo, this repository dogfoods the framework on itself:
its own `.sourcebook` — a populated world summary, lore, regions, bosses,
rumors, rulings, and campaign/encounter history — is live and is the actual source
of truth for this project's context and in-flight work, driven through the
same `cac` CLI/MCP surface described above rather than treated as a
placeholder. See
[Exploring this repository's sourcebook](#exploring-this-repositorys-sourcebook)
below to look at it yourself.

## Running the demo apps

`demo-api` and `demo-ui` are two independent servers, run in separate
terminals.

### demo-api

From the repository root:

```bash
uv sync
```

`demo-api` calls an LLM through [OpenRouter](https://openrouter.ai/keys), so
it needs an API key:

```bash
cp packages/demo-api/.env.example packages/demo-api/.env
# then edit packages/demo-api/.env and set OPENROUTER_API_KEY
```

Then start the server:

```bash
uv run uvicorn demo_api.main:app --app-dir packages/demo-api/src --reload
```

Serves on http://localhost:8000 — Swagger UI at `/docs`, health check at
`/health`.

### demo-ui

```bash
cd packages/demo-ui
npm install
npm run dev
```

Serves on http://localhost:5173. In dev mode, requests to `/health` and
`/chat` are proxied to `demo-api` on port 8000 (see
`packages/demo-ui/vite.config.ts`), so start `demo-api` first to see the
header's status indicator go online and the chat UI respond.

## Exploring this repository's sourcebook

Since this repository drives its own `.sourcebook` through `cac`, its world
summary, lore, regions, bosses, rumors, rulings, and campaign/encounter history are
all inspectable the same way an agent session would read them. From the
repository root
(`cac` is an editable install inside this workspace's `.venv`, not a global
install, so it's only on `PATH` here via `uv run`):

```bash
uv sync
uv run cac world get              # project-level summary
uv run cac lore list              # standards and conventions in force
uv run cac region list            # documented paths within the repo
uv run cac boss list              # goals (bosses) and their identities
uv run cac campaign list          # every campaign and its status
uv run cac encounter list --campaign c001  # encounters in campaign c001
uv run cac rumor list             # backlog rumors awaiting triage
uv run cac ruling list --status recorded  # GM decisions awaiting triage
uv run cac docs get planning-workflow     # goals, context and triage
uv run cac docs get development-workflow  # campaigns, encounters and gates
uv run cac docs get workflow              # short task router
uv run cac docs get tool-reference  # exact tool and command contracts
```

An AI coding assistant working in this repository uses the equivalent
`crypts-and-commits` MCP tools instead (`world_get`, `lore_list`,
`region_list`, `boss_list`, `campaign_list`, `encounter_list`, `rumor_list`,
`ruling_list`, `docs_get`, and more) —
the same operations, over the same content, without shelling out.

### A worked example from this repository

This repository's first campaign, `c001-boss-edition`, built Boss Edition
itself. Its goals are recorded as two bosses, and ideas that came up along
the way are waiting as rumors:

```bash
uv run cac boss list                 # b001-boss-records, b002-rumor-records
uv run cac boss get b001             # status, owning campaign, goal and success criteria
uv run cac campaign get c001         # bosses: [b001..., b002...], boss_link current
uv run cac rumor list --status open  # r001, r002, r003
uv run cac rumor get r001            # summary, free-text origin, history
```

Both bosses are `available` and owned by c001 (`campaign: c001-boss-edition`).
Completing c001 will vanquish them. b002 depends on b001, because rumor
promotion targets bosses. The three rumors are open backlog for the next
planning round, which will promote each to a boss or dismiss it. c001 opened
before any boss records existed, so its bosses were linked afterwards by a
recorded developer override; see `cac encounter get c001/e025`. In normal
use, select bosses into a campaign before opening it.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
