---
archived: false
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:21:18Z'
depends_on: []
kind: scripted
name: e001-mutant-check-script
regions:
- crypts-and-commits
status: draft
updated_by: John Hoff
updated_on: '2026-12-22T05:21:21Z'
---

## Requirements

Build a repository-only helper script that tests one mutation of one `cac.core` module against a disposable copy and reports what happened. The mutation-testing wanderer (defined in the next encounter) will use it; the agent still decides what to mutate.

- **One command per check.** The caller names a module under `packages/crypts-and-commits/src/cac/core/`, the exact text to replace and its replacement. A baseline mode runs the same tests without a mutation.
- **Never touches the checkout.** Every check works in its own temporary copy and removes it afterwards. No tracked, untracked or ignored file in the checkout is created or changed.
- **Proves the copy is tested.** Each test process confirms that it imported `cac` from the copy. If it did not, the result is an error, never `survived`.
- **Two scopes.** The default runs the module's matching test file, `tests/core/test_<module>.py`. A full option runs the whole suite, split into parts that run at the same time.
- **Clear results.** Exactly one of:
  - `survived`: every selected test ran and passed;
  - `killed`: tests ran and at least one failed, with the failing tests listed;
  - `broken`: the tests could not run properly, for example an import or collection error;
  - `timeout`: a part exceeded its time limit.
- **Refuses bad input.** A replacement whose original text does not occur exactly once, changes nothing, or leaves Python that does not parse is refused before any test runs. So is a module outside `core/` or one without a matching test file.

## Rationale

c019's rulings settle that mutations happen only in a disposable copy (`c019-e000-mutate-a-disposable-copy`), that a script does the mechanical work (`c019-e000-mutation-helper-script`), and that survivors are confirmed by a split full suite (`c019-e000-mutant-cap-twenty`).

The worktree runs `cac` from its own source, so in-place mutations could make a `cac` command or MCP server restart write to the sourcebook with mutated code. A script also gives an unattended run one command to approve, instead of general edit and shell access.

Separating `broken` and `timeout` from `killed` matters because a run that never executed the tests would otherwise look like good coverage. Neither counts as a test gap.

A trial on 2026-12-21 at b88e15d, on Windows with 16 logical processors, supports the approach:

- With the copy's `src` first on `PYTHONPATH`, `cac` was imported from the copy despite the editable install, and an error added to the copy's `rumor.py` broke its tests (pytest exit code 2, a collection error).
- The 2,025 `crypts-and-commits` tests passed from the copy in 35 seconds, split by file into eight processes. The whole suite, including 33 `demo-api` tests, took about 4 minutes in one process. The trial did not run the `demo-api` tests from a copy.

## Plan

1. **Add the script** at `packages/crypts-and-commits/tools/mutant_check.py`, using only the standard library plus the pytest already in the environment. It sits outside `src/cac`, so it is not part of the built package and is not a `cac` command. Run it from the repository root as `uv run python packages/crypts-and-commits/tools/mutant_check.py`:
   - `baseline MODULE [--full]`
   - `check MODULE --old TEXT --new TEXT [--full]`
2. **Make the copy** in a new system temporary directory for each invocation, keeping the repository layout. Copy the root `pyproject.toml` (pytest settings); `src`, `tests`, `tools`, `pyproject.toml` and `README.md` of `crypts-and-commits`; and `src` and `tests` of `demo-api`. Skip caches. Copying named paths keeps `demo-api`'s `.env` and `.data` out. Remove the directory at the end, and report a failure to remove it.
3. **Validate and apply the mutation** in the copy only, with the refusals listed in Requirements.
4. **Run the tests** with the current interpreter, the copy as working directory, both copied `src` directories first on `PYTHONPATH`, inherited `PYTEST_ADDOPTS` removed, and bytecode and pytest caches off. A small pytest plugin written into the temporary directory checks inside each test process that `cac` and the target module came from the copy, and stops with a distinct exit code if not.
5. **Split the full suite** by test file into parts balanced by file size. Use half the logical processors, at most eight, so a run does not take over the machine. Give each part a time limit and end its whole process tree when it expires.
6. **Classify the result** from pytest's exit codes: 0 for every part is `survived`; 1 is `killed`; a collection error, internal error or no tests collected is `broken`. For the full suite, any `broken` or `timeout` part takes precedence over `killed`, and `killed` over `survived`, so an incomplete run is never reported as a clean result.
7. **Report** one JSON object: module, scope, result, failing tests, elapsed seconds, and short output for `broken` and `timeout`. Exit 0 whenever a result was classified, and nonzero with a clear message for refused input or a tool error, including a failed copy-import check.
8. **Add tests** in `packages/crypts-and-commits/tests/tools/test_mutant_check.py`, loading the script by path. Use tiny fixture packages, not the real suite, so the tests stay fast and a full-suite check never starts another one. Cover all four results, each refusal, a failed copy-import check, splitting and precedence, removal of the temporary directory, and an unchanged source tree.
9. **Document it** with one entry in the Tooling section of `CLAUDE.md`.

No packaged guide, `tool-reference.md` or skill template changes: the script is not a `cac` or MCP command and changes no framework behavior or procedure, so `cli-mcp-parity` and `workflow-doc-source-of-truth` need no update. The wanderer's definition and the permission entry belong to the next encounter.

## Verification

- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format .` are clean.
- `baseline rumor` and `baseline rumor --full` both report `survived`. The full run includes the `demo-api` tests, and its test count matches `uv run pytest -q`.
- Against the real `rumor.py`: removing a guard that `test_rumor.py` covers reports `killed` and names the failing tests; changing only a comment or docstring reports `survived`; and raising an error at import reports `broken`.
- A full-suite check finishes in about a minute on the development machine. Record the measured time.
- `git status --porcelain --ignored` is the same before and after these checks, and no temporary directory is left behind.
- `uv build --package crypts-and-commits`, written to a temporary output directory, produces a wheel that does not contain the script.

Limits: the checks run on Windows only. The first real use by a wanderer comes later in the campaign.
