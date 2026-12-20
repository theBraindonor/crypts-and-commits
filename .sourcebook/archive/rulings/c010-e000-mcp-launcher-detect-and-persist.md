---
archived: true
campaign: c010-worktree-readiness
created_by: John Hoff
created_on: '2026-12-20T00:01:50Z'
encounter: null
history:
- action: canonize
  by: John Hoff
  message: 'Planning session 2026-12-19: the world body''s World bullet now names
    the `mcp_launcher` setting (`uv`, `pdm` or `binary`) that `cac bootstrap init`
    resolves and stores. Precedence and detection details stay in tool-reference and
    the code.'
  'on': '2026-12-20T02:36:33Z'
name: c010-e000-mcp-launcher-detect-and-persist
origin: Developer (John Hoff), c010 b013 open question, 2026-12-19
resolution: 'Planning session 2026-12-19: the world body''s World bullet now names
  the `mcp_launcher` setting (`uv`, `pdm` or `binary`) that `cac bootstrap init` resolves
  and stores. Precedence and detection details stay in tool-reference and the code.'
status: canonized
summary: 'b013: bootstrap detects how it was launched (uv run / pdm run / installed),
  guarded to the project''s own venv, saves the result as world.md `mcp_launcher`
  (uv|pdm|binary), and prints what it detected. Precedence: --launcher option > world
  setting > detection > binary. Split into e003 (code) and e004 (docs).'
updated_by: John Hoff
updated_on: '2026-12-20T02:36:50Z'
---

## Decision

- **Detection.** `cac bootstrap init` detects which package manager launched it:
  - `uv run` sets `UV_RUN_RECURSION_DEPTH`;
  - `pdm run` sets `PDM_RUN_CWD` / `PDM_PROJECT_ROOT`;
  - an installed binary sets neither.

  uv or pdm is chosen only when the running interpreter's environment lies inside the project root. This keeps `uvx` / `uv tool run` and other foreign environments on the binary fallback.
- **Persistence.** The choice is saved as a world.md setting, `mcp_launcher: uv | pdm | binary`, so it is explicit, visible and changeable.
- **Precedence.**
  1. An explicit `--launcher` option.
  2. The existing world setting.
  3. Detection.
  4. The installed binary (see c010-e000-mcp-launcher-default-installed-binary).
- **Reporting.** Bootstrap prints what it detected and which launcher it used, including where that choice came from.
- **Registered commands.** `uv run cac-mcp`, `pdm run cac-mcp`, or today's absolute path, written to both `.mcp.json` and `.codex/config.toml`.

## Context

This answers b013's open question about where the choice is persisted. It was confirmed by an experiment on 2026-12-19 with uv and PDM 2.29.8 environment variables. The developer preferred detection plus a world setting over a config-only choice.

## Consequences

- World frontmatter gains a setting. This likely needs a schema version bump and migration-guide steps.
- The work is split into two encounters:
  - **e003:** the setting, detection, precedence, config writers, reporting and tests.
  - **e004:** the docs (tool-reference, migration-guide, README/QUICKSTART recommending uv) and a check of the cli-mcp-parity lore.
