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
status: draft
updated_by: John Hoff
updated_on: '2026-12-19T22:46:05Z'
---

## Requirements

Serves b012 (migrate workspace to uv). After e001 switches configuration, move every documented command and description of this repository's dev tooling from PDM to uv, with no PDM alternative documented (ruling c010-e000-uv-outright-switch).

- `CLAUDE.md` "Repository layout" and "Tooling": describe a uv workspace (`[tool.uv.workspace]`), and translate each command: `pdm install` -> `uv sync`; `pdm run pytest ...` -> `uv run pytest ...` (all three variants); `pdm run nox` -> `uv run nox`; `pdm run ruff ...` -> `uv run ruff ...`; `pdm run cac ...` -> `uv run cac ...`. Replace the "new dev-dependency group needs `pdm lock -d -G:all`" note with the uv equivalent (add the group under `[dependency-groups]` and to `[tool.uv] default-groups`, then `uv lock` / `uv sync`), and the "`cac` only on PATH via `pdm run`" note with `uv run`.
- `AGENTS.md`: CLI fallback commands run as `uv run cac ...`.
- `README.md`: workspace description (lines ~110, ~200-201), install/run blocks (~241, ~255, ~281-296, ~312-316) use `uv sync` / `uv run`.
- `packages/demo-api/README.md`: `pdm install` -> `uv sync`, `pdm run uvicorn ...` -> `uv run uvicorn ...`, `pdm run pytest packages/demo-api -q` -> `uv run pytest packages/demo-api -q`.
- `docs/QUICKSTART.md` and `docs/CHANGELOG.md`: QUICKSTART is checked and updated only where it describes this repo's dev workflow (instructions for bootstrapped projects' own installs are b013's scope); add a CHANGELOG entry under the unreleased section noting the PDM-to-uv workspace migration and uv_build backend.
- `packages/crypts-and-commits/tests/core/test_bootstrap.py` line ~243 uses `pdm run pytest -q` as an example Bash command in a hook test; change it to `uv run pytest -q` for consistency (behavior unaffected).
- Packaged docs (`packages/crypts-and-commits/src/cac/core/templates/docs/*.md`) and skill templates: confirm none describes this repo's PDM dev workflow. `tool-reference.md`'s `[tool.pdm.workspace]` is an example of literal bracketed text, not a command, and stays. Test fixtures using `[tool.pdm...]` as arbitrary bracketed literals stay.
- Do not edit `.sourcebook/` content or deployed `.claude/skills` / `.agents/skills` copies. The `crypts-and-commits` region summary ("Python >=3.11 in a PDM workspace") is sourcebook content: propose the replacement wording to the developer and, only with approval, update it via `region_set_summary`.

## Rationale

b012's success condition requires every documented command to move from `pdm ...` to `uv ...` across CLAUDE.md, AGENTS.md, README/QUICKSTART/docs, packaged docs and the noxfile (done in e001). Assistants follow CLAUDE.md/AGENTS.md literally, so a stale `pdm run` would break their next test run once PDM config is gone. Splitting this from e001 keeps the configuration change verifiable on its own and lets the docs describe commands that have actually been run.

## Plan

1. Run `git grep -n -i pdm -- ':!.sourcebook' ':!*.lock'` to get the live inventory (expected: the files listed in Requirements plus test fixtures).
2. Edit `CLAUDE.md`, `AGENTS.md`, `README.md`, `packages/demo-api/README.md` and `docs/QUICKSTART.md` with the translations above, keeping surrounding wording and structure.
3. Add the `docs/CHANGELOG.md` entry.
4. Update the `test_bootstrap.py` example command.
5. Review packaged docs and skill templates for dev-workflow PDM references; change only real dev-workflow mentions.
6. Propose the `crypts-and-commits` region summary rewording to the developer; apply via `region_set_summary` only if approved.
7. Run each documented command once (`uv sync`, `uv run pytest -q`, the single-file pytest form, `uv run pytest --cov --cov-report=html -q`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run cac world get`, `uv run nox --list`) to confirm the docs are accurate.

## Verification

- `git grep -n -i pdm -- ':!.sourcebook' ':!*.lock'` returns only intentional literal-bracket fixtures/examples (`[tool.pdm...]` in CLI tests and `tool-reference.md`) and the CHANGELOG migration entry; no `pdm install`, `pdm run`, `pdm lock` or "PDM workspace" text remains.
- Every command named in CLAUDE.md "Tooling" runs successfully as written.
- `uv run pytest -q` passes and ruff is clean (`uv run ruff check .`, `uv run ruff format --check .`).
- The region summary is either updated with developer-approved wording or the developer declined, recorded with `encounter_record_message`.
