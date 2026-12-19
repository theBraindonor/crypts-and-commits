---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-19T22:45:43Z'
depends_on: []
kind: scripted
name: e001-uv-workspace-migration
regions:
- crypts-and-commits
- demo-api
status: completed
updated_by: John Hoff
updated_on: '2026-12-19T23:18:07Z'
---

## Requirements

Serves b012 (migrate workspace to uv). Replace PDM with uv as this repository's workspace, dependency and build tooling, per rulings c010-e000-uv-outright-switch, c010-e000-uv-build-backend and c010-e000-uv-wheel-content-diff. Documentation of commands is e002; this encounter changes configuration only.

- Root `pyproject.toml`: replace `[tool.pdm]`, `[tool.pdm.dev-dependencies]` and `[tool.pdm.workspace]` with a uv workspace (`[tool.uv.workspace] members = ["packages/crypts-and-commits", "packages/demo-api"]`), `[tool.uv.sources]` entries marking both packages `{ workspace = true }`, and PEP 735 `[dependency-groups]` equivalent to today's groups (`dev` = both workspace packages, `test` = pytest + pytest-cov, `lint` = ruff, `nox` = nox), with `[tool.uv] default-groups` set so a plain `uv sync` installs all of them (matching `pdm install`). The root project stays non-distributable (`[tool.uv] package = false`). Update the pytest `integration` marker description's `pdm run pytest -q` text to `uv run pytest -q`.
- `packages/crypts-and-commits/pyproject.toml`: `[build-system]` becomes `uv_build`; add `[tool.uv.build-backend]` with `module-name = "cac"` (src layout) so the `cac` package and all its non-Python packaged files (`core/templates/**`) ship in the wheel; remove `[tool.pdm]`.
- `packages/demo-api/pyproject.toml`: `[build-system]` becomes `uv_build` with `module-name = "demo_api"`; remove `[tool.pdm]`. It stays an installed workspace member (its tests import `demo_api`) and is never published.
- Delete `pdm.lock`; generate `uv.lock` with `uv lock` (replacing the stray untracked `uv.lock` currently in the working tree) and commit it.
- `.gitignore`: drop `.pdm-python`; ensure `.venv` stays ignored.
- `noxfile.py`: docstring invocation changes from `pdm run nox` to `uv run nox`; session logic (uv venv backend) is unchanged.
- This repo's `.mcp.json` and Codex config keep launching the MCP server: `uv sync` uses the same `.venv` location, so the existing absolute `.venv\Scripts\cac-mcp.exe` path must still resolve. Do not edit them unless that check fails (b013 owns launch-command changes).

## Rationale

b012's success conditions require a uv workspace with equivalent dev groups, `uv.lock` replacing `pdm.lock`, `demo-api` still installing and running, and the MCP server still launching. The developer ruled for an outright switch with no PDM path and for uv_build as the backend, so no PDM configuration or build dependency may remain. Packaged templates/docs are loaded via `importlib.resources` and the editable install used by tests cannot reveal files missing from a built wheel, hence the explicit before/after wheel diff. Doing the configuration first lets e002 document and verify the real `uv` commands.

## Plan

1. **Baseline wheel (before any change).** With the current PDM setup, build the crypts-and-commits wheel (`pdm build -p packages/crypts-and-commits --no-sdist -d <scratch>/pdm`, or `uv build --wheel packages/crypts-and-commits -o <scratch>/pdm`, which still uses pdm-backend at this point). Save its sorted file list (`python -m zipfile -l`, names only, excluding `*.dist-info/RECORD`) to the scratch directory. Scratch lives outside the repo.
2. Rewrite the root `pyproject.toml` as specified in Requirements.
3. Rewrite both member `pyproject.toml` files as specified (uv_build + module-name, no `[tool.pdm]`). Pin a compatible `uv_build` range per uv's documented form (e.g. `uv_build>=X,<Y` matching the installed uv).
4. Remove `pdm.lock` and the stray `uv.lock`; run `uv lock`, then `uv sync` to rebuild `.venv` (all default groups).
5. Update `.gitignore` and the `noxfile.py` docstring.
6. **uv wheel.** `uv build --wheel packages/crypts-and-commits -o <scratch>/uv`; produce the same sorted file list and diff it against the baseline. Expected differences are limited to dist-info metadata naming/generator fields; every `cac/**` file (including `core/templates/**` `.md`, skill and Codex hook files) must be present in both. Fix module/include config for any missing file and rebuild until the diff is clean or explained.
7. Install the uv-built wheel into a throwaway venv in scratch and run `cac docs list` and `cac docs get tool-reference` from it, confirming packaged docs load outside the editable install.
8. Run the checks in Verification.

## Verification

- `git ls-files | grep -i pdm` shows no `pdm.lock`, and `git grep -n "tool.pdm\|pdm-backend\|pdm.backend\|\.pdm-python" -- ':!.sourcebook' ':!packages/crypts-and-commits/tests'` returns nothing in configuration files (test fixtures using `[tool.pdm...]` as arbitrary bracketed literal text are out of scope and stay).
- `uv lock --check` succeeds; `uv sync` from a clean `.venv` installs both workspace packages editable plus pytest, pytest-cov, ruff and nox.
- `uv run pytest -q` passes (crypts-and-commits and demo-api suites) with no new skips.
- `uv run ruff check .` reports zero errors and `uv run ruff format --check .` reports no diffs.
- `uv run cac --help` and `uv run cac-mcp` start (the latter until interrupted), and the absolute `cac-mcp` path in `.mcp.json` exists after `uv sync`.
- `uv run uvicorn demo_api.main:app --app-dir packages/demo-api/src` starts and `GET /health` responds (no OpenRouter key needed for health).
- The wheel file-list diff from Plan step 6 is clean or every difference is recorded with `encounter_record_message` and explained; the wheel-installed `cac docs get tool-reference` succeeds.
- `uv run nox --list` lists the `tests` sessions (a full nox run is not required here).

## Log

### Review - 2026-12-19T22:50:58Z - John Hoff

Independent lore review of c010/e001 (scripted; regions crypts-and-commits, demo-api) against clean-tests-and-lint, cli-mcp-parity, console-best-practices, demo-api-uses-cac-core-directly, skills-authored-only-in-templates and workflow-doc-source-of-truth: PASS-WITH-NOTES. The Plan is config-only (uv workspace, PEP 735 groups, uv_build for both members, uv.lock replacing pdm.lock) and consistent with rulings c010-e000-uv-outright-switch, -uv-build-backend and -uv-wheel-content-diff; the baseline-vs-uv wheel file-list diff plus a wheel-installed `cac docs get tool-reference` covers the importlib.resources packaging risk; the clean-tests-and-lint gate is preserved via `uv run pytest -q` and `uv run ruff check`/`format --check`; demo-api keeps calling cac.core in-process via workspace sources; no CLI/MCP, console, skill-template or packaged-doc changes (docs deferred to e002). Notes: (1) stop the running cac-mcp server or use the `uv run cac` fallback before `uv sync`/the clean-`.venv` check, since Windows locks `.venv\Scripts\cac-mcp.exe`; (2) `.gitignore` has no explicit `.venv` entry - add one or state reliance on the venv's internal .gitignore; (3) list the expected remaining non-config PDM grep matches (CLAUDE.md, docs) owned by e002; (4) sourcebook context (clean-tests-and-lint body, crypts-and-commits region body, demo-api lore wording) will still say `pdm run`/PDM workspace and needs a ruling or note for world-planner triage; (5) not verified: CI workflows or other scripts invoking pdm, `.codex/config.toml`, and sdist parity.

### Opened - 2026-12-19T22:56:11Z - John Hoff

Opened with developer approval. Review notes adopted: explicit `.venv/` in .gitignore; pause for the developer to disconnect the MCP server before `uv sync` (Windows exe lock); list e002-owned leftover PDM matches in the log. Sourcebook PDM wording is deferred to e002 (developer leaning: replace every PDM reference with uv, to be decided when e002 starts).

### Message - 2026-12-19T22:57:09Z - John Hoff

Plan steps 1-7 (pre-sync) done. Baseline wheel built with pdm-backend (via `uv build`): 95 files. Root pyproject now a uv workspace (package=false, default-groups dev/test/lint/nox, workspace sources, PEP 735 groups); both members use `uv_build>=0.11.25,<0.12` with module-name `cac` / `demo_api`; [tool.pdm] removed everywhere. pdm.lock removed (git rm), stray uv.lock replaced by a fresh `uv lock` (100 packages; `uv lock --check` ok). .gitignore: `.pdm-python` replaced by explicit `.venv/` (review note 2); noxfile docstring -> `uv run nox`. Wheel diff: uv_build adds explicit directory entries (cac/, cac/cli/, ..., dist-info/); excluding directory entries the two wheels' file lists are IDENTICAL (95 files, 48 under templates/). The uv wheel installed in a throwaway venv serves `cac docs list` and `cac docs get tool-reference` (669 lines) correctly. Next: `uv sync`, which needs the developer to disconnect the running MCP server first (Windows locks .venv\Scripts\cac-mcp.exe).

### Message - 2026-12-19T23:08:20Z - John Hoff

Verification run (MCP server disconnected by the developer; logged via uv run cac). The developer ran the first uv sync, which reused the PDM-created .venv (based on PDM-managed CPython 3.11). To satisfy 'uv sync from a clean .venv' I removed .venv and the stale untracked .pdm-python and re-ran uv sync: uv created .venv on CPython 3.14.6 (its default; no .python-version pin) with both workspace packages editable plus pytest, pytest-cov, ruff and nox. Results on the clean venv: uv lock --check ok; uv run pytest -q 1795 passed; ruff check clean and ruff format --check 387 files already formatted; uv run cac --help ok; .venv/Scripts/cac-mcp.exe (the absolute .mcp.json/.codex path) exists and answers an MCP initialize handshake; demo-api uvicorn GET /health -> {"success":true} (my uvicorn processes stopped afterwards); uv run nox --list shows tests-3.11..3.14. Config grep: no pdm.lock, no tool.pdm/pdm-backend/.pdm-python in config files. Remaining PDM text, owned by e002: CLAUDE.md, README.md, AGENTS.md, packages/demo-api/README.md, tests/core/test_bootstrap.py example command, and literal-bracket examples ([tool.pdm.workspace] in CLAUDE.md:62, tool-reference.md:50, tests/cli fixtures). Observations for the developer: (a) the fresh uv lock resolved current versions rather than pdm.lock's pins, so many dependencies moved (e.g. mcp 2.0.0->2.4.0, openai 2.53->3.74, fastapi 0.141->0.168, langchain-openai 1.4->1.8, langgraph 1.2->1.3, typer 0.27->0.29, ruff 0.16->0.17); all tests still pass. (b) the dev interpreter changed from 3.11 to 3.14 by default.

### Completed - 2026-12-19T23:18:07Z - John Hoff

Developer confirmed completion. All Verification items passed on a clean uv-created .venv (see log). Added .python-version = 3.14 per ruling c010-e001-python-3-14-dev-interpreter (uv sync unchanged, Python 3.14.6); dependency upgrades accepted per c010-e001-accept-uv-dependency-upgrades.
