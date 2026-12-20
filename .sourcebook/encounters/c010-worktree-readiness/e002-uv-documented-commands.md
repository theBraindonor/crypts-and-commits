---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:45:59Z'
depends_on:
- e001-uv-workspace-migration
kind: scripted
name: e002-uv-documented-commands
regions:
- crypts-and-commits
- demo-api
- demo-ui
status: completed
updated_by: John Hoff
updated_on: '2026-12-19T23:56:20Z'
---

## Requirements

Serves b012 (migrate workspace to uv). After e001 switched configuration, replace every PDM reference in this repository and in the sourcebook's live context records (world, lore, regions) with its uv equivalent, documenting no PDM alternative (rulings c010-e000-uv-outright-switch, c010-e002-replace-every-pdm-reference and c010-e002-rewrite-console-lore-example).

**Scope boundary.** Context records (world, lore, region) are rewritten. Planning and history records (bosses, campaigns, encounters, rulings, rumors, including e001, b012 and the c010 rulings) keep their PDM text as written: they are frozen designs or historical records of the migration itself. Archived records of any type (e.g. rumor r010) are likewise untouched.

**Repository docs and commands**
- `CLAUDE.md` "Repository layout" and "Tooling": describe a uv workspace (`[tool.uv.workspace]`, https://docs.astral.sh/uv/concepts/projects/workspaces/), and translate each command: `pdm install` -> `uv sync`; `pdm run pytest ...` -> `uv run pytest ...` (all three variants); `pdm run nox` -> `uv run nox`; `pdm run ruff ...` -> `uv run ruff ...`; `pdm run cac ...` -> `uv run cac ...`. Replace the "new dev-dependency group needs `pdm lock -d -G:all`" note with the uv equivalent (add the group under `[dependency-groups]` and to `[tool.uv] default-groups`, then `uv sync`, which relocks), and the "`cac` only on PATH via `pdm run`" note with `uv run`. State the Python requirement (`>=3.11`, development on 3.14 via `.python-version`, per c010-e001-python-3-14-dev-interpreter). The architecture note's sample `[tool.pdm.workspace]` becomes `[tool.uv.workspace]`.
- `AGENTS.md`: CLI fallback commands run as `uv run cac ...`.
- `README.md`: workspace description (~110, ~200-201), install/run blocks (~241, ~255, ~281-296, ~312-316) use `uv sync` / `uv run`.
- `packages/demo-api/README.md`: `pdm install` -> `uv sync`, `pdm run uvicorn ...` -> `uv run uvicorn ...`, `pdm run pytest packages/demo-api -q` -> `uv run pytest packages/demo-api -q`.
- `docs/CHANGELOG.md`: add an `## [Unreleased]` section above `## [0.4.0]`, following the file's existing Keep a Changelog style (short lead paragraph, then `### Changed`), noting the PDM-to-uv workspace migration, the uv_build backend (wheel contents unchanged) and Python 3.14 as the development interpreter. `docs/QUICKSTART.md` describes installing `cac` into other projects (`pip install`), which is b013's scope; it is checked for PDM text but otherwise left alone.
- **Unexpected hits.** Any PDM reference the step-1 inventory finds beyond those listed here (other packaged docs, hook templates, scripts) gets the same uv translation in this encounter, and is recorded with `encounter_record_message`.

**Code, packaged docs and tests (sample text only, behavior-neutral)**
- `packages/crypts-and-commits/src/cac/core/templates/docs/tool-reference.md` line ~50: sample `[tool.pdm.workspace]` -> `[tool.uv.workspace]`.
- CLI test fixtures in `packages/crypts-and-commits/tests/cli/` (`test_boss.py`, `test_campaign.py`, `test_common.py`, `test_encounter.py`, `test_lore.py`, `test_prime.py`, `test_region.py`, `test_ruling.py`, `test_rumor.py`, `test_world.py`): `[tool.pdm.workspace]` -> `[tool.uv.workspace]` and `[tool.pdm]` -> `[tool.uv]`, in inputs and assertions alike. `[tool.uv]` is not a Rich style tag, so the fixtures still exercise literal-bracket preservation.
- `packages/crypts-and-commits/tests/core/test_bootstrap.py` line ~243: example Bash command `pdm run pytest -q` -> `uv run pytest -q`.
- Skill templates: confirm none mentions PDM (no edit expected). Deployed `.claude/skills` / `.agents/skills` copies are never edited.

**Sourcebook context records (via lore/region tools only, after developer approval of exact text)**
- `clean-tests-and-lint` lore: summary `pdm run pytest -q` -> `uv run pytest -q`; body `pdm run pytest -q`, `pdm run ruff check .`, `pdm run ruff format .` -> `uv run ...` equivalents. Nothing else changes.
- `console-best-practices` lore: summary example `(e.g. [tool.pdm.workspace])` -> `(e.g. [tool.uv.workspace])`; body sentence "`[tool.pdm.workspace]`, `[tool.ruff]`, and a `[[wiki-link]]` all silently vanished" -> "`[tool.uv.workspace]`, `[tool.ruff]`, and a `[[wiki-link]]` all silently vanished" (ruling c010-e002-rewrite-console-lore-example). Nothing else changes.
- `demo-api-uses-cac-core-directly` lore body: "same PDM workspace" -> "same uv workspace".
- `crypts-and-commits` region: summary "in a PDM workspace" -> "in a uv workspace"; body tooling bullet "**PDM workspace** (`[tool.pdm.workspace]` ...)" -> "**uv workspace** (`[tool.uv.workspace]` in the repo root `pyproject.toml`, locked in `uv.lock`)"; Commands section `pdm install` -> `uv sync` (install workspace packages and the default dev-dependency groups) and `pdm run ...` -> `uv run ...`.
- `demo-ui` region: summary "(npm, outside the PDM workspace)" -> "(npm, outside the uv workspace)"; body "not part of the PDM workspace, which covers only Python packages" -> "not part of the uv workspace, which covers only Python packages".
- The world record and the remaining lore (`cli-mcp-parity`, `skills-authored-only-in-templates`, `workflow-doc-source-of-truth`) and the `demo-api` region are re-read to confirm they contain no PDM text.

## Rationale

b012 requires every documented command to move from `pdm ...` to `uv ...`. Assistants follow CLAUDE.md, AGENTS.md and the `clean-tests-and-lint` gate literally, and since e001 removed PDM, the `pdm run` commands they name no longer work. The developer ruled that every PDM reference goes from live context, including sourcebook wording and sample bracketed strings, so no stale PDM text misleads a later session. History and frozen planning records stay as written because they describe the migration itself. Sourcebook changes go through the MCP tools with developer-approved text, per the sourcebook guardrail. The first independent review rejected an earlier draft for missing `console-best-practices` and for a Verification limited to three named records; this draft covers every live context record, including `demo-ui`, which is why that region is now assigned.

## Plan

1. Run `git grep -n -i -I pdm -- ':!.sourcebook' ':!*.lock'` for the live inventory; handle any unexpected hits as above.
2. Edit `CLAUDE.md`, `AGENTS.md`, `README.md` and `packages/demo-api/README.md` with the translations above, keeping surrounding wording and structure.
3. Add the `docs/CHANGELOG.md` `[Unreleased]` entry; check `docs/QUICKSTART.md`.
4. Replace the sample bracketed text in `tool-reference.md` and the CLI test fixtures, and the `test_bootstrap.py` example command.
5. Grep skill templates for PDM (expect none).
6. Present the exact new summary/body text for the three lore records and two regions to the developer; on approval apply with `lore_update` / `lore_set_summary` and `region_update` / `region_set_summary`.
7. Run each documented command once as written (`uv sync`, `uv run pytest -q`, the single-file pytest form, `uv run pytest --cov --cov-report=html -q`, `uv run ruff check .`, `uv run ruff format .` then `uv run ruff format --check .`, `uv run cac world get`, `uv run nox --list`).

## Verification

- `git grep -n -i -I pdm -- ':!.sourcebook' ':!*.lock'` returns only the CHANGELOG migration entry.
- Every live context record contains no `pdm` (case-insensitive) in summary or body: `world_get`, every `lore_list` entry via `lore_get`, and every `region_list` entry via `region_get`, read directly. (The search index is currently stale and rebuilding it is developer-only, so `index_search` is used only if the developer has rebuilt it.)
- Every command named in CLAUDE.md "Tooling" runs successfully as written.
- `uv run pytest -q` passes (the changed fixtures still assert literal bracketed output) and ruff is clean (`uv run ruff check .` zero errors, `uv run ruff format --check .` no diffs).

## Log

### Review - 2026-12-19T23:45:55Z - John Hoff

Independent review: PASS-WITH-NOTES. All six applicable lore items are honored. clean-tests-and-lint is the Verification gate, through `uv run pytest -q` and clean ruff check/format, with the lore itself reworded but not changed in substance. For console-best-practices, the move from `[tool.pdm...]` to `[tool.uv...]` in the fixtures and tool-reference.md is behavior-neutral and still exercises `markup=False`, and rewriting the lore's own example follows ruling c010-e002-rewrite-console-lore-example. cli-mcp-parity is not triggered, since no command or tool changes. skills-authored-only-in-templates is honored: templates are only grepped and deployed copies are never touched. Under workflow-doc-source-of-truth, the tool-reference sample-text edit is non-substantive and needs no mirror update. demo-api-uses-cac-core-directly is unaffected apart from wording. All sourcebook edits go through the lore and region tools with developer-approved text, per the guardrail. The reviewer's own run of the step-1 git grep matched every listed file and line, with no unexpected hits. The world record and the remaining lore and regions contain no PDM text, and the five records that do (clean-tests-and-lint, console-best-practices, demo-api-uses-cac-core-directly, crypts-and-commits, demo-ui) are each scoped with exact replacements. Notes: (1) ruling c010-e002-replace-every-pdm-reference names only three records, and the wider coverage relies on its "every reference" wording plus the console ruling, which triage may want to record. (2) The new CLAUDE.md statements about `.python-version`, `default-groups` and `uv run nox` depend on e001's config, which this review did not read; step 7's command runs are the check for them.

### Opened - 2026-12-19T23:46:44Z - John Hoff

Opened with developer approval after PASS-WITH-NOTES re-review.

### Message - 2026-12-19T23:47:35Z - John Hoff

Steps 1-5 done. Step-1 inventory matched the listed files exactly (no unexpected hits). CLAUDE.md: layout now a uv workspace with uv_build (also replaced the PDM-specific "distribution = false" wording for demo-api with "never published"), Tooling commands all `uv ...`, Python line notes 3.14 via .python-version, new-group note uses [dependency-groups] + default-groups + uv sync, PATH note `uv run`, sample text [tool.uv.workspace]. AGENTS.md, README.md and packages/demo-api/README.md commands -> uv. CHANGELOG [Unreleased] entry added (Changed: uv workspace, uv_build with unchanged wheel contents, Python 3.14 pin, re-resolved dependencies). QUICKSTART has no PDM text. tool-reference.md sample and 10 CLI test files: [tool.pdm.workspace] -> [tool.uv.workspace], [tool.pdm] -> [tool.uv]; test_bootstrap.py example command -> uv run pytest -q. Skill templates: no PDM text. `git grep -i -I pdm` outside .sourcebook/locks now matches only the CHANGELOG entry. Next: step 6, developer approval of sourcebook wording.

### Message - 2026-12-19T23:55:53Z - John Hoff

Steps 6-7 done. Step 6: with developer approval of the exact text, updated via lore_update/region_update: clean-tests-and-lint (summary + body commands -> uv run), console-best-practices (summary example + body sentence -> [tool.uv.workspace]), demo-api-uses-cac-core-directly (body: same uv workspace), crypts-and-commits region (summary, tooling bullet, Commands), demo-ui region (summary + body). No other text changed. Verification: world + all 6 lore + all 3 regions read via the CLI (680 lines) contain 0 case-insensitive 'pdm'; `git grep -i -I pdm` outside .sourcebook/locks matches only the CHANGELOG [Unreleased] entry. Documented commands run as written: uv sync (no changes), uv run pytest -q (1795 passed), single-file form (53 passed), uv run pytest --cov --cov-report=html -q (1795 passed, htmlcov/index.html written), uv run ruff format . (unchanged) + format --check (391 formatted), ruff check clean, uv run cac world get ok, uv run nox --list shows tests-3.11..3.14. Observation: the coverage run reports 276 ResourceWarnings (unclosed sqlite3 connections), which Python 3.13+ surfaces; pre-existing, out of scope, captured as rumor r019-close-sqlite-connections.

### Completed - 2026-12-19T23:56:20Z - John Hoff

Developer confirmed completion. All Verification items passed (see log); b012's documented-command and sourcebook-wording conditions are met.
