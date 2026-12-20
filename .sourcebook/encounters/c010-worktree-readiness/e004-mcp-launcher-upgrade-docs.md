---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T01:18:29Z'
depends_on:
- e003-mcp-launcher-detection
kind: scripted
name: e004-mcp-launcher-upgrade-docs
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T01:38:48Z'
---

## Requirements

Finish b013's documentation. Ruling c010-e003-docs-split-and-developer-bootstrap-checks reserved these items for this encounter. e003 already shipped the launcher code and the contract docs (`tool-reference.md`, `planning-workflow.md`, `CLAUDE.md`, the CHANGELOG `### Added` entry). This encounter covers the rest. Ruling c010-e004-next-release-is-0-5-0 sets the release number.

Every launcher statement written here must match the owning contract in `tool-reference.md` (the Bootstrap contract) and `planning-workflow.md` ("MCP launcher setting" and "Developer-only maintenance → Bootstrap"). Precedence is: the `--launcher` option, then a stored world `mcp_launcher`, then detection, then `binary`. Detection runs only when no value is stored. Bootstrap writes the setting only when it is absent or when `--launcher` changes it. Detection accepts uv/pdm only when the running interpreter's environment (`sys.prefix`) lies inside the project root. The packaged docs and the Quickstart restate these facts in their own words. They do not cite sourcebook records such as encounter logs.

1. **Migration guide upgrade steps** (`packages/crypts-and-commits/src/cac/core/templates/docs/migration-guide.md`). These are for projects bootstrapped before the `mcp_launcher` setting existed.
   - Add a new subsection, `### Upgrading from 0.4.0 to 0.5.0`, at the top of "Version-specific migrations" (newest first, per "Maintaining this guide"). The next release is 0.5.0 per ruling c010-e004-next-release-is-0-5-0. The package version in `pyproject.toml` and the CHANGELOG `[Unreleased]` heading stay as they are; both are release-time steps for the developer. The stale "Boss Edition" intro text is rumor r020 and out of scope here.
   - The subsection states:
     - The setting is additive within schema version 1: no record migration, schema bump or guardrail suspension.
     - An existing registration (the absolute `cac-mcp` path) keeps working unchanged until the developer re-runs `cac bootstrap init`.
     - **First re-run.** The world has no `mcp_launcher` yet, so detection runs.
       - Run through `uv run` / `pdm run`, with cac installed in the project's own environment, it stores and registers `uv` / `pdm`.
       - A plain installed `cac` (pip, pipx, `uv tool`, or another project's venv) stores and registers `binary`, so the registration does not change.
     - **Switching after a value is stored.** Once `mcp_launcher` is stored, including a `binary` stored by an earlier re-run, detection is no longer consulted. Running bootstrap through `uv run` alone does not switch it. To switch, the developer either:
       - runs `cac bootstrap init --launcher uv|pdm|binary`, which stores the new value and rewrites both registrations; or
       - runs `cac world set mcp_launcher VALUE`, then re-runs bootstrap.
     - **Prerequisite for `uv` / `pdm`.** cac must be installed in the project's own environment, kept inside the project root, e.g. as a dev dependency in the project's `.venv`. `uv run cac-mcp` / `pdm run cac-mcp` resolve the environment of the checkout the client starts in.
       - A venv kept outside the project (e.g. via `UV_PROJECT_ENVIRONMENT`, or PDM's centralized venvs) is not detected; bootstrap falls back to `binary`.
       - `--launcher` still forces the choice, but the developer must make sure `uv run cac-mcp` / `pdm run cac-mcp` actually resolves from the project. Otherwise keep `binary`.
     - **After changing launcher.**
       - Restart or reconnect the MCP clients.
       - Package-manager registrations carry no working directory, so they rely on the client starting the server inside the project. Codex does not document its default working directory for stdio servers, so check that the server starts the first time Codex runs with a `uv` or `pdm` launcher. Keep `binary` if it does not.
     - Agents do not run bootstrap. Choosing the launcher is the developer's decision.
   - In "Upgrade in distinct stages" step 3 (Redeploy framework assets), add one sentence: bootstrap also resolves the MCP launcher and rewrites the MCP registrations to match. Point at the new subsection.
2. **Quickstart recommends uv** (`docs/QUICKSTART.md`).
   - Step 1 (Install) leads with uv for projects with a `pyproject.toml`: `uv add --dev crypts-and-commits`, installing into the project's own environment. It gives `pdm add -dG dev crypts-and-commits` as the PDM equivalent.
   - For projects without a Python project file (CAC can drive non-Python projects), it gives a global install as the fallback: `pip install crypts-and-commits`, or a tool installer such as `uv tool install crypts-and-commits` / `pipx install crypts-and-commits`. These register the `binary` launcher.
   - One sentence explains why uv is recommended: per-checkout environments suit git worktrees.
   - Step 2 (Bootstrap) shows `uv run cac bootstrap init`, with the pdm and plain forms.
   - The "Registers the MCP server" bullet says, consistent with the precedence above:
     - the launcher is detected on the first run (`uv run` / `pdm run` in the project's own environment, else the installed binary);
     - it is stored as `mcp_launcher` and printed;
     - later runs keep the stored value;
     - `--launcher` changes it.
   - Add an "Optional MCP launcher setting" subsection next to "Optional branch settings". It shows `cac world get`, then `cac bootstrap init --launcher uv` (or `cac world set mcp_launcher uv` followed by re-running bootstrap). It notes the project-environment prerequisite and that `binary` remains the fallback.
   - Exact commands are checked against `uv add --help` / `uv tool install --help` / `pdm add --help` before writing. If pdm or pipx isn't installed locally, use their documentation's syntax, and say in the Log which source was used.
3. **README** (`README.md`). In the Documentation list, the Quickstart bullet mentions that installation recommends uv. No other README text describes installation or MCP registration for adopters. The development-workspace `uv run` text is b012's and already correct.
4. **CHANGELOG.** Add an `[Unreleased]` `### Changed` bullet: the Quickstart recommends uv and the migration guide covers switching launchers.
5. **`cli-mcp-parity` check.**
   - Confirm that the `--launcher` option needs no MCP counterpart, because bootstrap is a permanent CLI-only exception.
   - Confirm that `tool-reference.md` states every fact in:
     - (a) `cac bootstrap init --help` (launcher values, precedence, world write);
     - (b) the `world_set` MCP description and the `cac world set --help` text, which now name `mcp_launcher` and its values.
   - Confirm (b)'s two descriptions agree with each other.
   - Fix any gap in `tool-reference.md`, or in the descriptions if they overstate it. Record the result with `encounter_record_message`.
   - The lore's `index rebuild` "developer directly" wording is b010's to change, not this encounter's. No lore text changes here.
6. Tests and ruff are clean.

## Rationale

b013's success conditions require `migration-guide.md` (upgrading already-bootstrapped projects) and README/QUICKSTART to be updated and to recommend uv, and require the `cli-mcp-parity` lore to be checked. Ruling c010-e003-docs-split-and-developer-bootstrap-checks deferred exactly these from e003. Until they land, an existing project has no written path from its absolute-binary registration to a worktree-friendly `uv run cac-mcp`. Completing this clears b013 for campaign completion, leaving b010.

The Quickstart currently leads with a global `pip install`. That resolves to the `binary` launcher, which pins every worktree to one environment, the problem b013 exists to solve. Leading with a project-local uv install makes first-run detection pick `uv`. A global fallback stays for non-Python projects.

The first draft was rejected because it presented "run bootstrap through uv run" as an unconditional switch, which contradicts the documented precedence once a value is stored. This revision ties every upgrade path to that precedence. It drops the reference to an encounter log from adopter-facing text, adds the out-of-project venv case, and widens the parity check to the `world_set` descriptions.

## Plan

1. Run `uv add --help`, `uv tool install --help` (and `pdm add --help` / `pipx --help` if available) to confirm the command syntax.
2. Re-read the `tool-reference.md` Bootstrap contract and the `planning-workflow.md` launcher/Bootstrap paragraphs. Use them as the wording source for every launcher fact below.
3. Edit `migration-guide.md`: add the `Upgrading from 0.4.0 to 0.5.0` subsection and the one-sentence pointer in stage 3. Edit only the packaged template under `src/cac/core/templates/docs/`.
4. Edit `docs/QUICKSTART.md` (steps 1 and 2, the MCP bullet, the new optional subsection) and the README Quickstart bullet.
5. Add the CHANGELOG `### Changed` bullet.
6. `cli-mcp-parity` check:
   - Read `uv run cac bootstrap init --help` and `uv run cac world set --help` (both print help only; neither runs bootstrap nor writes).
   - Read the `world_set` MCP docstring in `packages/crypts-and-commits/src/cac/mcp/world.py`.
   - Compare these against `tool-reference.md`. Fix any gap, keeping MCP and CLI descriptions in agreement; if a description changes, update its existing drift-guard/whitespace tests as needed.
   - Record the outcome with `encounter_record_message`.
7. Mirror grep. Search `templates/docs`, `templates/skills`, `README.md`, `docs/QUICKSTART.md`, `CLAUDE.md` and `AGENTS.md` for `pip install`, `mcp_launcher`, `--launcher` and "detect". Confirm no remaining adopter-facing text contradicts the uv recommendation or the precedence.
   - Any fix to a skill goes only in `packages/crypts-and-commits/src/cac/core/templates/skills/{claude,codex}/**`, never in the deployed `.claude/skills/` / `.agents/skills/` copies. The developer redeploys.
   - Record any justified non-change with `encounter_record_message`.
8. Run `uv run ruff format .`, `uv run ruff check .` and `uv run pytest -q`. Existing docs tests (registry, size caps) must still pass.

## Verification

- `uv run pytest -q` passes. `uv run ruff check .` and `uv run ruff format --check .` are clean.
- `uv run cac docs get migration-guide` shows the new 0.5.0 subsection, confirming the packaged doc is served. `migration-guide.md` stays under any docs size cap enforced by tests.
- A side-by-side read confirms that the migration subsection and the Quickstart state the same precedence as `tool-reference.md` and `planning-workflow.md`: stored value beats detection, and `--launcher` beats a stored value.
- The developer reads the Quickstart and the migration-guide subsection, confirms the recommended commands and upgrade paths, and confirms completion. The agent does not run bootstrap, `uv add` or `uv tool install` in this repo or any project; the commands are documented, not exercised.
- The `cli-mcp-parity` outcome is recorded in the encounter log.

## Log

### Review - 2026-12-20T01:27:31Z - John Hoff

PASS-WITH-NOTES: Reviewed against clean-tests-and-lint, cli-mcp-parity, workflow-doc-source-of-truth, skills-authored-only-in-templates and console-best-practices. Every launcher fact in the Requirements matches the owning contracts in tool-reference.md (Bootstrap) and planning-workflow.md (MCP launcher setting / Bootstrap): `--launcher` > stored `mcp_launcher` > detection > `binary`, detection only when nothing is stored, a world write only when the value is absent or `--launcher` changes it, the `sys.prefix`-in-root rule with the out-of-project venv fallback, and the no-cwd/Codex caveat. The plan fixes the rejected first draft's unconditional "run through uv run" switch. Upgrade text goes only in the packaged migration-guide template, newest-first. The parity check covers bootstrap help and `world_set` MCP/CLI description agreement against tool-reference, with drift and whitespace tests updated if text changes. Skill fixes are limited to templates, and the tests/ruff gate is in Plan and Verification. Notes for execution: QUICKSTART L38-40 ("your own edits to `.sourcebook/` content are never touched") should be qualified now that bootstrap writes `mcp_launcher` to world.md, and the step-7 grep terms would miss it. The Quickstart existing-installation paragraphs (L42-57) should point to the new 0.5.0 migration subsection. The stale "Boss Edition keeps schema 1" Quickstart line belongs with r020's release-framing cleanup.

### Opened - 2026-12-20T01:34:35Z - John Hoff

Developer approved opening after the PASS-WITH-NOTES re-review.

### Message - 2026-12-20T01:37:43Z - John Hoff

Implementation done.

- **Commands checked locally.**
  - `uv add --help`: `--dev` adds to the dev group.
  - `uv tool install --help`.
  - `pdm add --help` (PDM 2.29.8 installed): `-d/--dev`, `-G/--group`.
  - pipx is not installed. `pipx install crypts-and-commits` uses pipx's standard documented form.
- **migration-guide.md.**
  - A new `### Upgrading from 0.4.0 to 0.5.0` at the top of "Version-specific migrations" covers:
    - additive schema 1;
    - existing registrations unchanged until re-bootstrap;
    - first-re-run detection;
    - switching after a stored value (`--launcher`, or `world set` then re-run; `uv run` alone does not switch);
    - the project-environment prerequisite with the out-of-root venv fallback;
    - restarting clients and the Codex working-directory caveat, in the guide's own words;
    - that agents don't run bootstrap.
  - Stage 3 points at the new section. The file is now 28.2k characters.
- **QUICKSTART.md.**
  - Step 1 leads with `uv add --dev`, gives the PDM equivalent `pdm add -dG dev`, and a global fallback (`uv tool` / `pipx` / `pip`) for projects without a Python project file.
  - Step 2 shows the `uv run` / `pdm run` / plain bootstrap forms, and a new bullet describes launcher detection and storage.
  - A new "Optional MCP launcher setting" subsection follows the branch settings.
  - **Reviewer note 1.** The "never touched" sentence is qualified: bootstrap records `mcp_launcher` in world.md when it is missing or when `--launcher` changes it.
  - **Reviewer note 2.** The existing-installation paragraph points to the 0.5.0 migration section.
  - **Reviewer note 3.** The "Boss Edition keeps schema 1" line is left in place for r020; the rumor was updated to cover it.
- **README.** The Quickstart bullet says "uv recommended".
- **CHANGELOG.** An Unreleased `### Changed` bullet.
- **cli-mcp-parity: no change needed.**
  - `--launcher` rides on bootstrap, a permanent CLI-only exception, so no MCP counterpart is needed.
  - `cac bootstrap init --help` states the three values with their commands, "Saved as world.md mcp_launcher", and the default chain saved → detected → binary. `tool-reference.md`'s Bootstrap contract states all of these and more: the conditional world write, the detection env vars, the prefix guard and the exit-1 failure.
  - The `world_set` MCP docstring and `cac world set --help` agree on the facts: any string; branch names not validated against Git; `mcp_launcher` (uv, pdm or binary) validated only by bootstrap. Wording differs slightly ("the developer's bootstrap" vs `cac bootstrap init`). `tool-reference.md` states the same facts.
  - No description or contract changed.
- **Mirror grep: no further changes.**
  - Searched `templates/docs`, `templates/skills`, README, QUICKSTART, CLAUDE.md and AGENTS.md for `pip install` / `mcp_launcher` / `--launcher` / detect / pipx / `uv tool` / "never touched".
  - Skill templates have no hits, so no skill change is needed.
  - The CLAUDE.md lines already match the precedence.
  - The `development-workflow.md` hits ("Rumors are never touched", "does not detect") are unrelated.
- **Side-by-side precedence read.** The migration section and the Quickstart both state option > stored > detection > binary, with detection only while nothing is stored, matching `tool-reference.md` and `planning-workflow.md`.
- **Verification.**
  - `uv run ruff format .`: 399 unchanged. `ruff check` is clean. `uv run pytest -q`: 1826 passed.
  - `uv run cac docs get migration-guide` serves the new section.
- **Pending.** The developer's read-through and confirmation.

### Completed - 2026-12-20T01:38:48Z - John Hoff

The developer read the Quickstart and migration-guide changes and confirmed completion. All verification passed:
- tests (1826 passed) and ruff;
- the served migration guide shows the 0.5.0 section;
- the side-by-side precedence read;
- the cli-mcp-parity check, with no change needed.

b013's documentation success conditions are now met. The stale release framing stays with r020.
