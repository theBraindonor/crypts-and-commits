---
archived: false
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T00:02:39Z'
depends_on: []
kind: scripted
name: e003-mcp-launcher-detection
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T01:15:35Z'
---

## Requirements

`cac bootstrap init` registers the crypts-and-commits MCP server with a launcher chosen per project. This covers b013's code success conditions plus the contract documentation for that change, in the same change. This encounter is governed by these rulings:
- c010-e000-mcp-launcher-detect-and-persist
- c010-e000-mcp-launcher-default-installed-binary
- c010-e003-docs-split-and-developer-bootstrap-checks

e004 keeps three items:
- the migration-guide upgrade steps for already-bootstrapped projects;
- README/QUICKSTART recommending uv;
- the `cli-mcp-parity` lore check.

1. **Launchers.** There are three: `uv`, `pdm` and `binary`.
   - `uv` registers command `uv` with args `["run", "cac-mcp"]`.
   - `pdm` registers command `pdm` with args `["run", "cac-mcp"]`.
   - `binary` registers today's absolute `cac-mcp` path from `resolve_cac_mcp_executable()` with args `[]`.
   - The same command and args go into `.mcp.json` (`mcpServers.crypts-and-commits`) and `.codex/config.toml` (`mcp_servers.crypts-and-commits`).
   - Existing merge semantics are kept:
     - other servers and keys are preserved;
     - `default_tools_approval_mode` and the Codex guard-hook handling are untouched;
     - "changed" is reported only when the entry actually differs.
2. **Detection.** It reads the bootstrap process environment.
   - `UV_RUN_RECURSION_DEPTH` present → `uv`.
   - Otherwise `PDM_RUN_CWD` or `PDM_PROJECT_ROOT` present → `pdm`.
   - Otherwise nothing.
   - **Venv guard.** uv or pdm counts only when the running interpreter's environment (`sys.prefix`, resolved) lies inside the project root (resolved). Otherwise the result records the launcher as seen but rejected as a foreign environment, e.g. `uvx` / `uv tool run` or another project's venv, and resolution falls back to the binary.
   - Detection is a pure function of `(root, environ, prefix)`, with injectable arguments, so it is testable without real launchers.
3. **Persistence.** A new world frontmatter setting, `mcp_launcher`, holds one of `uv | pdm | binary`.
   - It is additive within schema version 1, like the branch settings, so there is no schema bump.
   - Unlike the branch settings it has **no** effective default in `_to_world`, and the packaged world template does not seed it. Absence means "not yet decided" and triggers detection.
4. **Precedence.**
   1. The new `cac bootstrap init --launcher uv|pdm|binary` option (validated by Typer as a choice).
   2. A valid existing world `mcp_launcher`.
   3. Detection.
   4. `binary`.

   Bootstrap writes the resolved value to world.md (via `world_core.set_attribute`) only when the setting is missing, or when `--launcher` differs from the stored value. A stored value outside the three choices fails cleanly through `fail`, naming the value and the allowed choices, before any config is written.
5. **Reporting.** Bootstrap prints:
   - what it detected (uv / pdm / nothing, including a rejected foreign environment with its prefix);
   - the launcher used and where it came from (option / world.md / detected / default);
   - whether world.md was updated;
   - a note when a stored or explicit choice differs from detection.

   Existing config "changed" reporting is unchanged. Per console-best-practices, every interpolated value that the CLI didn't write itself is passed through `rich.markup.escape` before printing, inside `fail` messages as well, since `fail` wraps the message in markup: the stored `mcp_launcher` value, the interpreter prefix path and the project path.
6. **Contract documentation**, updated in this same change (workflow-doc-source-of-truth, cli-mcp-parity):
   - **`templates/docs/planning-workflow.md`.** This guide owns the world record and developer-only maintenance.
     - In "World", add a "MCP launcher setting" subsection next to "Branch settings": `mcp_launcher`, its values, no effective default, who sets it, and that it can be changed with `world_set` / `cac world set`.
     - In "Developer-only maintenance → Bootstrap", describe launcher detection, the venv guard, precedence, `--launcher`, the printed report, and the registered commands.
   - **`templates/docs/tool-reference.md`.**
     - In the World section, the `world_set` paragraph names `mcp_launcher` as a recognised key with its three values. It notes that `world_set` accepts any string and that bootstrap validates the value.
     - Add a short developer-only `cac bootstrap init [--launcher uv|pdm|binary]` contract: the option, precedence, the world write, the printed lines, the invalid-stored-value failure and exit code 1, and the registered commands. Keep the existing "never exposed over MCP" statement.
   - **The `world_set` docstrings** (`mcp/world.py` and the CLI `cac world set` command) name `mcp_launcher` alongside the branch settings. world_set stays generic, with no new validation.
   - **`CLAUDE.md`.** The `world.md` bullet in "The sourcebook domain model" lists `mcp_launcher` with the branch settings, and the bootstrap provisioning sentence mentions the launcher-dependent registration.
   - **`docs/CHANGELOG.md`.** Add an `### Added` entry under `[Unreleased]`.
   - **No change needed:**
     - The skill templates do not enumerate world settings or bootstrap options, and agents never run bootstrap.
     - `development-workflow.md` mentions bootstrap only as developer-only and does not list world settings.
     - `branching-guide.md` covers only the branch settings.

     Step 7 of the Plan confirms these by grep.
7. Tests and ruff are clean.

## Rationale

Bootstrap writes an absolute `cac-mcp` path derived from the running interpreter, which pins every session to the venv of the checkout that ran bootstrap, so a git worktree would drive the main checkout's `cac`. A package-manager run command resolves the environment of whichever checkout the MCP client launches it in, which b014 (worktree support) needs.

The developer chose to detect how bootstrap was invoked rather than guess from lockfiles. A project may lock with uv or PDM without depending on cac (installed globally via uv tool or pipx), where `uv run cac-mcp` would fail; the venv guard covers that. The choice is stored in world.md so it is explicit, visible and changeable, and printed so the developer sees what was detected.

The contract docs ship with the code because workflow-doc-source-of-truth forbids deferring an owning-doc update to a follow-up. The manual bootstrap runs are the developer's because bootstrap is developer-only.

## Plan

1. **`core/config.py`.** Add `MCP_LAUNCHER_KEY = "mcp_launcher"`, the launcher constants (`MCP_LAUNCHER_UV/PDM/BINARY`), `MCP_LAUNCHERS`, and the env-var name constants used by detection.
2. **`core/bootstrap.py`.**
   - `LauncherDetection` (frozen dataclass): `launcher: str | None`, `seen: str | None`, `prefix: Path`.
   - `detect_launcher(root, environ=None, prefix=None)`, applying the env-var rules and the venv guard via `Path.resolve()` + `is_relative_to`.
   - `LauncherChoice` (frozen): `launcher`, `source` (`option|world|detected|default`), `detection`, `world_updated: bool`.
   - `InvalidLauncherError(ValueError)`.
   - `resolve_launcher(root, option=None, *, environ=None, prefix=None) -> LauncherChoice`. It reads world metadata via `world_core.read_world`, raises on a bad stored value, applies the precedence, and persists via `world_core.set_attribute` only when needed.
   - `mcp_server_command(launcher) -> tuple[str, list[str]]`.
   - `initialize_mcp_config(root, launcher=MCP_LAUNCHER_BINARY)` / `initialize_codex_config(root, launcher=MCP_LAUNCHER_BINARY)` build the entry from `mcp_server_command`. The defaults keep existing callers and tests on binary behavior.
3. **`cli/bootstrap.py`.**
   - Add the `--launcher` option (a `str` Enum of the three values, default None).
   - After `initialize_world` and the schema-version report, call `resolve_launcher`. On `InvalidLauncherError`, call `fail` with an escaped message.
   - `_report_launcher` prints the detection and choice lines, with escaped interpolations.
   - Pass the launcher to both config initializers.
4. **Docstrings.** Update `mcp/world.py::world_set` and the `cli/world.py` set-command docstring to name `mcp_launcher`.
5. **Documentation.** Edit `planning-workflow.md`, `tool-reference.md`, `CLAUDE.md` and `docs/CHANGELOG.md` as in Requirement 6. Templates are edited only under `packages/crypts-and-commits/src/cac/core/templates/`, never the deployed copies.
6. **Tests.**
   - **`tests/core/test_bootstrap.py`:**
     - `detect_launcher`: uv inside root; pdm via each env var; uv priority over pdm; none; foreign prefix rejected with `seen` set.
     - `resolve_launcher`: each precedence source; world persisted only when missing or changed by the option; invalid stored value raises.
     - `mcp_server_command` for all three launchers.
     - Both config writers for uv and pdm: command and args, idempotent "changed", switching launcher reports changed, other servers preserved.
   - **`tests/cli/test_bootstrap.py`** (CliRunner):
     - `--launcher uv` writes `uv run cac-mcp` to both configs and `mcp_launcher: uv` (read via `world_core.read_world`).
     - A re-run without the option keeps uv and reports world.md as the source.
     - An invalid `--launcher` value is rejected.
     - An invalid stored value exits 1 before configs are written, and its bracketed value prints literally.
     - Output includes the detection line.
   - An autouse fixture in both bootstrap test modules clears `UV_RUN_RECURSION_DEPTH` / `PDM_RUN_CWD` / `PDM_PROJECT_ROOT`, because the suite itself runs under `uv run`. Existing assertions on the absolute binary path keep passing.
7. **Doc-mirror grep.** Grep `templates/` (docs and skills), `CLAUDE.md`, `AGENTS.md` and `README.md` for `planning_branch`, `world_set` and `bootstrap init`, to confirm no other place lists world settings or bootstrap options without `mcp_launcher` / `--launcher`. Update any such place found, or record the justification with `encounter_record_message`.
8. Run `uv run ruff format .`, `uv run ruff check .` and `uv run pytest -q`.

## Verification

- `uv run pytest -q` passes. `uv run ruff check .` and `uv run ruff format --check .` are clean.
- **Launch check (agent).** An MCP `initialize` handshake against `uv run cac-mcp`, started with cwd at this repo's root, answers successfully. This shows the registered uv command launches the server from the checkout on Windows. POSIX is covered by the platform-neutral command form: a bare `uv` / `pdm` resolved on PATH.
- **Manual bootstrap checks (developer-run; the agent never runs bootstrap).** The agent prepares a scratch git repo outside this repository with `git init` and a git identity, using no bootstrap. It hands the developer these commands, each run from that scratch directory:
  - (a) `uv run --project <this repo> cac bootstrap init`. Expected: uv seen but rejected as a foreign environment, and the binary registered.
  - (b) `<this repo>/.venv/Scripts/cac bootstrap init --launcher uv`. Expected: `uv run cac-mcp` in both configs and `mcp_launcher: uv` written.
  - (c) The same command without `--launcher`. Expected: uv kept, with world.md reported as the source.

  The agent then reads the scratch `.mcp.json` / `.codex/config.toml` directly and the world via `uv run cac world get` with the scratch dir as cwd. It confirms the results match.
- This repo's own `.mcp.json` / `.codex/config.toml` are not rewritten by the agent. Re-bootstrapping this repo stays a developer step.

## Log

### Review - 2026-12-20T00:12:28Z - John Hoff

Independent lore review: PASS-WITH-NOTES. clean-tests-and-lint is honored: pytest, ruff check and ruff format are gated in Plan step 8 and in Verification, and the autouse fixture clears launcher env vars for isolation, not to dodge failures. cli-mcp-parity is honored: bootstrap stays a CLI-only exception, the world_set docstrings change in both mcp/ and cli/, tool-reference becomes at least as specific, and the logic lives in core/bootstrap.py. Notes: add a drift-guard test derived from config.MCP_LAUNCHERS if any description lists the launcher values, and build the CLI --launcher Enum from that same constant. console-best-practices is honored by escaping values the CLI didn't write itself with rich.markup.escape, including inside fail, and testing a bracketed stored value. workflow-doc-source-of-truth is honored: planning-workflow and tool-reference change in the same change, and a mirror grep is planned. Keep the planning-workflow additions within the 40k cap. The migration-guide deferral to e004 rests on ruling c010-e003-docs-split-and-developer-bootstrap-checks. skills-authored-only-in-templates is not triggered. Flagged but unverified: (1) whether existing migration-guide statements become inaccurate before e004 lands; (2) whether Codex launches MCP servers with cwd at the project root, which `uv run cac-mcp` depends on; (3) whether settings.json and skill deployment run after launcher resolution, so an invalid stored value fails before any config is written; (4) the venv guard falls back to binary for out-of-root venvs, which should be documented.

### Opened - 2026-12-20T00:12:52Z - John Hoff

Developer approved opening after the PASS-WITH-NOTES re-review.

### Message - 2026-12-20T00:16:21Z - John Hoff

Reviewer flag (2), Codex working directory: the Codex docs (learn.chatgpt.com, MCP and config-reference pages, read 2026-12-19) list an optional `mcp_servers.<id>.cwd` key, "working directory for the MCP stdio server process". They do not say which directory a stdio server starts in when `cwd` is omitted, and do not say whether a relative `cwd` is accepted. e003 therefore registers `uv run cac-mcp` / `pdm run cac-mcp` without `cwd`. An absolute `cwd` would pin the checkout and defeat worktrees. Both `uv run` and `pdm run` discover the project by searching upward from their working directory, so a session started anywhere inside the project works. This remains unverified for Codex in practice; the developer should check it the first time Codex runs with a uv or pdm launcher. The docs note it, and the binary launcher remains the fallback. Reviewer flag (3) is confirmed in code: `resolve_launcher` runs before every config writer, including `.claude/settings.json` and skill deployment, and a CLI test asserts that no config file exists after an invalid stored value fails.

### Message - 2026-12-20T00:19:22Z - John Hoff

Implementation done.
- **Code.**
  - `core/config.py` holds the launcher constants.
  - `core/bootstrap.py` adds `detect_launcher`, `resolve_launcher`, `mcp_server_command`, `InvalidLauncherError`, and a `launcher` parameter on both config writers. `LauncherChoice` also carries `stored`, the previous value, so the report can say "was ...".
  - `cli/bootstrap.py` adds the `--launcher` Enum, built from `MCP_LAUNCHERS` (reviewer note), and `_report_launcher` with escaped interpolations.
  - The MCP and CLI `world_set` descriptions name `mcp_launcher`.
- **Tests.** 31 new tests, including a drift guard asserting that the `--launcher` Enum equals `MCP_LAUNCHERS` and that the bootstrap help and both `world_set` descriptions name every launcher (reviewer note).
- **Docs.**
  - `planning-workflow.md` gets an "MCP launcher setting" subsection and a Bootstrap paragraph. It documents the venv-guard fallback for out-of-root venvs (reviewer flag 4) and the unverified Codex cwd. The file is 32.8k → about 35k characters, under the 40k cap.
  - `tool-reference.md` gets the `mcp_launcher` paragraph and a "Bootstrap (developer-only)" contract with a launcher/command table.
  - `CLAUDE.md` updates the world bullet and the bootstrap sentence.
  - The CHANGELOG gets an Unreleased `### Added` entry, and the intro no longer claims nothing changes for installers.
- **Step 7 mirror grep.**
  - The skill templates mention `world_set` and bootstrap only generically and list no world settings, so no change is needed.
  - `branching-guide` covers only the branch settings.
  - `development-workflow` and `workflow.md` list no settings or bootstrap options.
  - README and QUICKSTART mention `cac bootstrap init` / branch settings; these are e004's (README/QUICKSTART uv recommendation) per ruling c010-e003-docs-split-and-developer-bootstrap-checks.
- **Reviewer flag (1).** `migration-guide.md` mentions bootstrap only for hook redeployment and the guardrail list. No statement becomes inaccurate; the upgrade steps remain e004's.
- **Verification so far.**
  - `uv run ruff format .`: 396 unchanged. `ruff check` is clean. `uv run pytest -q`: 1826 passed.
  - An MCP initialize handshake against `uv run cac-mcp` with cwd at the repo root answered with serverInfo crypts-and-commits.
- **Pending.** The developer's manual bootstrap checks (a)-(c), run in a scratch git repo prepared without bootstrap.

### Message - 2026-12-20T01:12:41Z - John Hoff

Developer ran manual bootstrap checks (a)-(c) in the scratch repo. Agent inspection afterwards:
- `.mcp.json` holds `crypts-and-commits` = {command: "uv", args: ["run", "cac-mcp"]}.
- `.codex/config.toml` holds `[mcp_servers.crypts-and-commits]` with command "uv", args ["run", "cac-mcp"] and default_tools_approval_mode "approve". The PreToolUse guard hook is still registered.
- World (via `cac world get`, scratch cwd): `mcp_launcher: uv`, created 01:11:17Z, updated 01:11:53Z.

The world stamps are consistent with (a) storing `binary` at creation, (b) switching to uv, and (c) leaving world.md unwritten.

### Completed - 2026-12-20T01:15:35Z - John Hoff

The developer confirmed completion. All verification passed:
- tests and ruff;
- the `uv run cac-mcp` handshake;
- the developer's scratch-repo bootstrap checks (a)-(c).

The developer then re-bootstrapped this repo. Detection chose uv from the project's own `.venv` and stored `mcp_launcher: uv` in world.md. The Codex default working directory is still unverified and is documented as such. Worktree bootstrap instructions and the CodeGraph rebuild belong to b014's documentation, so no rumor was recorded for them, per the developer.
