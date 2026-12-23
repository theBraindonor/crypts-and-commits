---
archived: false
campaign: c028-release-0-5-0
created_by: John Hoff
created_on: '2026-12-23T05:20:12Z'
depends_on:
- e001-release-documentation
kind: scripted
name: e002-version-and-release-check
regions:
- crypts-and-commits
- demo-api
- demo-ui
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T05:36:13Z'
---

# e002 Version and release check

## Requirements

1. Every version marking reads 0.5.0:
   - `pyproject.toml` (workspace root), `packages/crypts-and-commits/pyproject.toml` and `packages/demo-api/pyproject.toml`, now 0.4.0;
   - the three matching entries in `uv.lock`;
   - `packages/demo-ui/package.json` and `packages/demo-ui/package-lock.json`, now 0.3.0, because the 0.4.0 release skipped them.
2. In `docs/CHANGELOG.md`, the `[Unreleased]` heading becomes `[0.5.0] - DATE - Wandering Around with Crypts and Commits`, in the format of the 0.3.0 heading. DATE is the day this encounter is executed, in the developer's local time.
3. The release gate passes on Python 3.11, 3.12, 3.13 and 3.14 at the final version.
4. The built wheel and source distribution are correct, and the wheel works in an empty project and as an upgrade from 0.4.0.
5. The developer receives the exact remaining release steps.

## Rationale

The version markings, changelog heading and package are what users see of a release, and a wrong one cannot be corrected on PyPI under the same version number. The test suite runs from this workspace, so it cannot show that the published package contains its templates, or that a new or existing project can use it. Building and trying the wheel does.

## Plan

1. Set the version in the three `pyproject.toml` files, then run `uv lock` and `uv sync`. Confirm that the `uv.lock` diff changes only the three workspace versions. If it changes a dependency, stop and ask the developer.
2. In `packages/demo-ui`, run `npm version 0.5.0 --no-git-tag-version`, and confirm that only the version lines change.
3. Set the changelog heading.
4. Run the checks under Verification. Run independent ones at the same time, including one `uv run nox -s tests-VERSION` process for each Python version.
5. Build the wheel and source distribution into the session's scratch directory, not the repository. List the wheel's contents and compare them with the package source, so that every template, guide and skill file is present. Check the version, the entry points and the PyPI description in its metadata.
6. Try the wheel in two empty Git projects in the scratch directory:
   - **New project:** `uv init`, then `uv add --dev` with the wheel.
   - **Upgrade:** the same with 0.4.0 from PyPI, bootstrapped and given one lore entry and one region, then upgraded to the wheel and bootstrapped again.

   The assistant prepares the projects and gives the developer the exact commands. **The developer runs every `cac bootstrap init`**, because the assistant may not run it in scratch or temporary directories.
7. After bootstrap, the assistant checks both projects with the installed `cac`: `cac world get`, `cac docs list`, `cac index rebuild` and `cac index status`; four skills deployed for each client; and `uv run cac-mcp` answering an MCP client that lists its tools and reads the world. In the upgraded project, the earlier lore and region must be unchanged. The new project also creates and enables a wanderer.
8. If a check finds a product defect, stop and decide with the developer.
9. Report the remaining release steps: merge, tag `v0.5.0`, the GitHub release text and the publish command. The assistant does none of them.

Only version metadata and the changelog heading change. No `core/`, `cli/`, `mcp/`, template or skill file changes, so no guide or mirror needs an update.

## Verification

- A search for `0.4.0` and `0.3.0` in the version files finds no remaining project version, and `uv run cac` is installed from version 0.5.0.
- `uv lock --check` passes, and the lockfile diffs hold only the version changes.
- All four nox sessions pass, which includes the phase guide size budget.
- `uv run pytest -q` passes, `uv run ruff check .` reports no errors and `uv run ruff format --check .` reports no changes.
- `npm run test`, `npm run lint` and `npm run build` pass in `packages/demo-ui`.
- The wheel's contents and metadata match step 5, and both trials pass step 7.

Limit: the trials run on Windows only.

## Log

### Review - 2026-12-23T05:22:16Z - John Hoff

PASS-WITH-NOTES. Independent review checked the Plan against all six applicable lore items and found no conflict. Tests, ruff and the four-version release gate are required; every scratch-directory bootstrap is run by the developer; no skill, template, CLI, MCP or core file changes; and the Plan justifies making no guide update. The stated current versions and changelog heading format match the files, and both phase guides are under the 40,000-character budget. Notes for execution: (1) inspect the source distribution's contents as well as the wheel's, since Requirement 4 covers both; (2) in both trials, check the stored `mcp_launcher` and the `.mcp.json` and `.codex/config.toml` registrations; (3) if any fix is made, agree its scope with the developer and repeat the gate, build and trials on the final tree; (4) recheck the changelog date at release handoff. Unverified: a running MCP server may lock `cac-mcp.exe` during `uv sync` on Windows. Recommendation: PROCEED, because the notes add checks within the existing steps and do not change the approach.

### Message - 2026-12-23T05:22:19Z - John Hoff

Main-thread responses to the review, all to be handled during execution:

1. Source distribution: list its contents too, build a wheel from it, and compare that wheel's files with the directly built one.
2. Launcher: in both trials, check the stored mcp_launcher and the registrations in .mcp.json and .codex/config.toml. Both are expected to be uv.
3. Fixes: any fix needs its scope agreed with the developer first. The gate, build and trials are then repeated on the final tree.
4. Date: include a changelog date check in the release handoff.
5. Locked cac-mcp.exe: if uv sync is refused, ask the developer to disconnect the MCP server. Never stop a process this session did not start.
6. The untitled 0.4.0 changelog heading stays as it is. Its title exists only on the GitHub release, and changing it is outside this encounter.

### Message - 2026-12-23T05:35:16Z - John Hoff

Verification results at version 0.5.0. Only the reinstall into this repository's own environment is outstanding.

- Versions: all three pyproject.toml files, uv.lock, and demo-ui's package.json and lockfile read 0.5.0. The lockfiles changed only our own versions. The changelog heading is dated 2026-12-22 and titled.
- Release gate: 2,246 tests pass on each of Python 3.11, 3.12, 3.13 and 3.14, run side by side. Full suite: 2,279 pass. Ruff and uv lock --check are clean. demo-ui: 20 tests, lint and build pass.
- Package: the wheel, a wheel built directly from source, and the source distribution hold the same 108 files as the source, with 7 guides and 8 skill files. Metadata, entry points and the PyPI description are correct.
- New project: the developer's bootstrap detected uv, stored it and registered "uv run cac-mcp" for both clients. The registered server answered an MCP client with 109 tools and read the world. Four skills per client, 7 guides, fresh index, and a wanderer created and enabled.
- Upgrade from 0.4.0: with the new package and before re-running bootstrap, every record was unchanged, the index stayed fresh and the old absolute-path registration started the new server. After the developer re-ran bootstrap, both registrations use uv, the wanderer skill was added, all skill files match the templates, and the lore, region and rumor are unchanged. world.md gained mcp_launcher and a new update stamp, as documented.
- No product defect was found, so nothing was fixed or repeated.
- Deviation: uv sync could not replace cac-mcp.exe in this repository's .venv, because this session's MCP server uses it. The environment still reports 0.4.0 but runs the current source.

### Completed - 2026-12-23T05:36:13Z - John Hoff

The developer confirmed completion. The outstanding install is resolved: with the MCP server disabled, uv sync installed 0.5.0 into this repository's environment, and the index is fresh. Every verification item has passed.
