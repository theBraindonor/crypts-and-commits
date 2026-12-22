---
archived: false
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T19:22:02Z'
depends_on: []
kind: scripted
name: e001-quiet-exit-on-closed-pipe
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T19:30:04Z'
---

# e001 Exit quietly when the output pipe closes

## Requirements

- When `cac` writes to a pipe that has been closed early, for example by `head -1`, it exits 1 and prints nothing further: no traceback and no error message. This holds for every command, for `--help` at every level, and when `cac` is printing an error message.
- It applies to stdout and stderr, so `cac ... 2>&1 | head -1` is covered, including for usage errors, which go to stderr.
- A closed pipe matters only if `cac` writes to it. If only stdout is closed, a usage error still shows its message on stderr and exits 2. If `cac` finishes writing before the pipe closes, its normal exit code stands.
- Genuine errors are unchanged. They still print their message and exit non-zero, including an `OSError` with the same error number (`EINVAL`) that does not come from writing output.
- Output to an open pipe, a file or a terminal is unchanged.
- The CLI contract states the behavior, including that exit 1 from a closed pipe does not prove a write command failed.

This covers r029 and the third success condition of b027, as narrowed by the ruling `c021-e001-powershell-check-is-no-traceback`. The other b027 items belong to a separate encounter.

## Rationale

Agents use the CLI when the MCP server is unavailable, and piping into `head` is common there. Today that fills their context with tracebacks and looks like a failure.

**Causes, from probes on 2026-12-22 (Windows 11, Git Bash, Python 3.14).**

- Windows reports the closed pipe as `OSError` with `EINVAL`, not as `BrokenPipeError`. rich and Typer already exit 1 quietly for a `BrokenPipeError`, but not for this. In addition, `invoke` in `cli/common.py` catches the `OSError` and prints it to the same closed pipe, which fails again. Of 14 combinations of commands and readers, 13 exited 120 with 100 to 238 lines on stderr. The other finished writing before its pipe closed.
- Translating the error is not enough for stderr. rich's `Console.on_broken_pipe` redirects only stdout to the null device, so unwritten stderr text probably fails again when Python exits, which gives exit code 120. The first independent review found this with `cac bogus` and `cac lore get`, and it was reproduced.

**Approach.** Handle the failure where it happens, in a wrapper around each output stream. When a write to a closed pipe fails, the wrapper redirects that stream's own descriptor to the null device, so nothing can fail again at exit, and raises `BrokenPipeError` with `EPIPE`. The libraries' existing handling then exits 1.

A throwaway prototype was run against pipes that were already closed, with stdout closed, stderr closed, and both closed. `--help`, `docs get tool-reference`, `boss get b999`, `bogus` and `lore get` exited 1 with no traceback whenever they wrote to a closed pipe, and kept their normal exit code otherwise. An earlier version without the redirect left complete output byte-for-byte the same and still printed a genuine error.

**Every platform.** The stderr problem comes from rich's handler, which is not specific to Windows, so macOS and Linux may have it too. The wrapper is therefore used for pipes on every platform. Only the conversion of `EINVAL` is limited to Windows. This was not tested on macOS or Linux.

**Alternative rejected.** Catching `OSError` around the whole CLI or in `invoke` would have to guess whether an `EINVAL` came from output or from a real problem, such as an invalid file name, which Windows can also report as `EINVAL`. It could hide genuine errors.

**Why not in the root callback.** `configure_output_encoding` runs there, but `--help` and some usage errors exit before the callback. The wrapping must happen before Click parses arguments.

**PowerShell.** In a probe with PowerShell 7.6.11, the unmodified code printed no traceback with either `Select-Object -First 1` or a native reader, and `$LASTEXITCODE` was empty afterwards. PowerShell appears to relay the output itself, so `cac` does not see the closed pipe. The developer confirmed that the PowerShell check is only that no traceback appears. That check passes without the fix too, so the evidence for the fix comes from Git Bash and the automated tests.

## Plan

1. **Add the handling in `packages/crypts-and-commits/src/cac/cli/common.py`.** Add a small raw-stream wrapper and a function that installs it.
   - The wrapper passes writes through. When a write fails with `EPIPE`, or with `EINVAL` on Windows, it redirects its own descriptor to the null device and raises `BrokenPipeError(errno.EPIPE, ...)`, chained from the original. Every other error passes through unchanged, with no redirect.
   - The function handles `sys.stdout` and `sys.stderr` on every platform, only when the stream's file descriptor is a pipe. It leaves alone files, terminals, test-capture buffers and streams with no usable descriptor.
   - It keeps the stream's encoding, error handling, newline handling and buffering, does not close the underlying descriptor, and does nothing the second time it runs.
2. **Install it before argument parsing.** In `cli/app.py`, give the root `Typer` a `TyperGroup` subclass whose `main` calls the function and then the normal `main`. This covers `--help` and usage errors, and needs no change to the `cac` entry point. `configure_output_encoding` stays where it is and must still work on the wrapped stream. If Typer does not allow this cleanly, stop and record the deviation before choosing another place.
3. **Do not touch the MCP server.** It has its own entry point and its own use of stdout. No command, argument or MCP tool changes, so there is nothing to mirror for CLI/MCP parity.
4. **Add tests in `packages/crypts-and-commits/tests/cli/`.**
   - Process tests that run the real CLI in a child process connected to a pipe whose reading end is already closed. They run on every platform, and none may show a traceback on a stream that is still open.
     - Stdout closed, expecting exit 1 and an empty stderr: a long `get`, `--help`, a command that prints its error on stdout, and a create command, which must also have saved its record.
     - Stderr closed, alone and together with stdout, expecting exit 1: an unknown command (`bogus`) and a missing argument (`lore get`).
     - Only stdout closed, with an unknown command: the message still appears on stderr and the exit code is 2.
   - Unit tests for the wrapper: `EPIPE`, and `EINVAL` on Windows, become `BrokenPipeError` and redirect the descriptor; `EINVAL` elsewhere and other errors, such as `ENOSPC`, pass through without a redirect; ordinary bytes are written unchanged.
   - Unit tests that the function leaves non-pipe and capture streams alone, and that a second call changes nothing.
   - A test that an `OSError` with `EINVAL` raised by a command, not by output, still prints its message and exits 1.
   - Each process test has a time limit, and all of them use a temporary sourcebook.
5. **Document it.** In `core/templates/docs/tool-reference.md`, under "Shared conventions", state the closed-pipe behavior and the caveat about write commands. Add an unreleased "Fixed" entry to `docs/CHANGELOG.md`. The phase guides do not describe CLI output handling, so they need no change.

## Verification

- Show that the process tests expecting exit 1 fail without the fix on Windows and pass with it.
- In Git Bash, pipe `uv run cac` into a reader and check `PIPESTATUS` and stderr. Use `| head -1` for a long `get`, and `| true` for `index status`, `lore list`, `--help` and `boss -h`. Each exits 1 with an empty stderr. Short output can finish before the pipe closes; if that happens, repeat the check and note it. The process tests are the reliable evidence.
- In Git Bash, run `uv run cac bogus 2>&1 | true` and `uv run cac lore get 2>&1 | true`. Each exits 1, with the same allowance for timing.
- In PowerShell, run a long `get` and `docs get tool-reference` piped to `Select-Object -First 1` and to a native reader. No traceback from `cac` appears.
- Compare complete output of a long `get` through an open pipe before and after the change. The bytes match.
- Run a command that fails for a real reason with its output not piped. The message shows and the exit code is non-zero.
- `uv run pytest -q` passes, `uv run ruff check .` reports no errors and `uv run ruff format --check .` reports no differences.

**Limits.** macOS and Linux are not checked by hand, as b027 decided. The process tests are written to run there, but this encounter runs them only on Windows.

## Log

### Review - 2026-12-22T19:26:29Z - John Hoff

Independent review: PASS-WITH-NOTES. The plan is consistent with all five applicable lore items: test and lint gates are in Verification; no command or MCP tool changes, so parity is unaffected; console markup handling is untouched; no skill text changes; and the behavior is documented in its owning guide, tool-reference.md, with a stated reason for leaving the phase guides alone. The installed Typer and rich source supports the diagnosis (rich redirects only stdout, Typer handles only EPIPE) and the choice to convert the error at the stream and install the wrapper before argument parsing. Scope matches b027's third success condition as narrowed by ruling c021-e001-powershell-check-is-no-traceback. Notes for execution: (1) the documented caveat should say that exit 1 from a closed pipe proves neither failure nor completion, since a command that prints before or between writes, such as bootstrap init, may stop partway; (2) simulate the platform in the EINVAL unit tests instead of skipping them. Prototype and PowerShell results were not reproduced by the reviewer, and macOS and Linux remain untested, as disclosed. Recommendation: PROCEED, because both notes fit within the existing Plan steps and neither conflicts with lore.

### Message - 2026-12-22T19:26:33Z - John Hoff

Responses to the review notes, to be handled during execution. (1) Step 5: the tool-reference caveat will say that after exit 1 from a closed pipe, a command may have completed, partly completed or not started, so the record should be checked before retrying. (2) Step 4: the EINVAL unit tests will simulate the platform instead of using skip markers. (3) The unpinned Typer and rich dependencies need no change here; the process tests are the guard if their broken-pipe handling changes.

### Opened - 2026-12-22T19:26:48Z - John Hoff

Developer approved opening after the passing re-review, 2026-12-22.

### Completed - 2026-12-22T19:30:04Z - John Hoff

Developer confirmed completion, 2026-12-22. When its output pipe closes early, `cac` now exits 1 and prints nothing, on stdout and stderr, including for `--help` and usage errors. The plan was followed without deviations, and both review notes were handled: the tool reference says the command may have completed, partly completed or not started, and the EINVAL tests simulate the platform.

Verification on Windows: the 9 new process tests that expect a quiet exit fail without the fix (exit 120) and all 20 new tests pass with it. Eight piped Git Bash commands exited 1; stderr was empty in the five where it was captured separately. PowerShell showed no `cac` traceback with either reader. Complete output through an open pipe was byte-for-byte the same with and without the fix, and genuine errors kept their messages and exit codes. All 2,176 tests pass, run in eight parallel parts, and ruff is clean.

Limits: macOS and Linux were not tested. In PowerShell, a native reader that stops early makes PowerShell print its own "The pipe is being closed" error, as it did before the fix.
