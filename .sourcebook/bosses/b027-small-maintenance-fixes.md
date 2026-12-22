---
archived: false
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T18:42:24Z'
depends_on: []
name: b027-small-maintenance-fixes
status: vanquished
summary: 'Clear three small, independent issues found during c020 and its planning:
  CLAUDE.md still says `demo-ui` is not yet added (r027); tests may not check that
  a resolved rumor, quest or ruling cannot be given the same resolution again (r028);
  and on Windows, `cac` ends in long tracebacks when its output pipe closes early,
  such as with `head`, instead of exiting 1 quietly (r029).'
updated_by: John Hoff
updated_on: '2026-12-22T20:31:05Z'
---

# Small maintenance fixes

## Goal

Clear three small, independent issues found during c020 and its planning. They share a goal because one short campaign can finish them, not because they depend on each other.

## Rationale

- **r027:** `CLAUDE.md` marks `packages/demo-ui` as not yet added, and its list implies that every package is built with `uv_build`. Both are wrong for `demo-ui`.
- **r028:** the source refuses to repeat a resolution (for example, dismissing a dismissed rumor), but the module tests may not protect that. This comes from reading the tests; no mutant was run.
- **r029:** agents use the CLI as the fallback when the MCP server is unavailable, where piping is common. A closed output pipe fills their context with tracebacks and can look like a real failure. The error handler in `cli/common.py` prints to the same closed pipe and fails again. Reproduced in Git Bash on 2026-12-22: `uv run cac encounter get c020/e002 | head -2` wrote about 250 lines of errors and exited with code 120.

## Decisions (planning 2026-12-22)

- **Exit code:** a closed output pipe exits 1 with no output. The rich and Typer libraries `cac` uses already do this for a normal broken pipe, so Windows will match them. A write command may already have saved its change when the pipe closes, so exit 1 in this case does not prove that the write failed.
- **Platforms:** verify in Git Bash and PowerShell on Windows, and add an automated test that runs on whatever platform the suite runs on. Manual macOS and Linux checks are not required.

## Success conditions

1. `CLAUDE.md` describes `demo-ui` as an existing npm package outside the uv workspace.
2. Each repeated-resolution case in r028 is checked with `mutant_check.py --full`, and any confirmed gap gets a test that catches it.
3. On Windows, in Git Bash and PowerShell, `cac` output piped to a command that stops reading early exits 1 with no traceback, covered by an automated test. Genuine errors still show and exit non-zero.

## Open questions

None at goal level.
