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
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T06:15:25Z'
---

## Requirements

Build a repository-only helper script that tests one mutation of one `cac.core` module against a disposable copy and reports what happened. The mutation-testing wanderer (defined in the next encounter) will use it; the agent still decides what to mutate.

- **Only the `crypts-and-commits` package.** `demo-api` and `demo-ui` are never mutated, copied or tested. In this encounter, "full suite" means every test under `packages/crypts-and-commits/tests`.
- **One command per check.** The caller names a module under `packages/crypts-and-commits/src/cac/core/`, the exact text to replace and its replacement. A baseline mode runs the same tests without a mutation.
- **Never touches the checkout.** Every check works in its own temporary copy and removes it afterwards. The script writes nothing inside the checkout.
- **Proves the copy is tested.** Each test process confirms that `cac` and the target module come from the copy. If they do not, the script reports an error, never a result.
- **Two scopes.** The default runs the module's matching test file, `tests/core/test_<module>.py`. A full option runs the full suite, split into parts that run at the same time.
- **Clear results.** Exactly one of:
  - `survived`: no selected test failed and every part ran to the end. The number of skipped tests is reported, so a survivor that only skipped tests might have caught is visible;
  - `killed`: tests ran and at least one failed, with the failing tests listed;
  - `broken`: the tests could not run properly, for example an import or collection error;
  - `timeout`: a part exceeded its time limit.
- **Refuses bad input.** A replacement whose original text does not occur exactly once, changes nothing, or leaves Python that does not parse is refused before any test runs. So is a module outside `core/` or one without a matching test file.

## Rationale

c019's rulings settle that mutations happen only in a disposable copy (`c019-e000-mutate-a-disposable-copy`), that a script does the mechanical work (`c019-e000-mutation-helper-script`), that survivors are confirmed by a split full suite (`c019-e000-mutant-cap-twenty`), and that checks cover only the `crypts-and-commits` package (`c019-e001-mutation-checks-core-package-only`).

The worktree runs `cac` from its own source, so in-place mutations could make a `cac` command or MCP server restart write to the sourcebook with mutated code. A script also gives an unattended run one command to approve, instead of general edit and shell access.

Separating `broken` and `timeout` from `killed` matters because a run that never executed the tests would otherwise look like good coverage. Neither counts as a test gap.

The demo packages stay out for two reasons. Some `demo-api` tests read this project's live world record, which the copy does not contain: 5 of its 33 tests failed from a copy, which would have made every full check report `killed`. And a mutant that only a `demo-api` test catches is still a gap in the core package's own tests.

Trials on 2026-12-21, on Windows with 16 logical processors, support the approach:

- With the copy's `src` first on `PYTHONPATH`, `cac` was imported from the copy despite the editable install.
- All 2,025 `crypts-and-commits` tests passed from a copy in 35 seconds, split by file into eight processes.
- An error raised at import gave pytest exit code 2 when a test file hit it during collection, and 4 when a `conftest.py` did.

## Plan

1. **Add the script** at `packages/crypts-and-commits/tools/mutant_check.py`, using only the standard library plus the pytest already in the environment. It sits outside `src/cac`, so it is not part of the built package and is not a `cac` command. Run it from the repository root as `uv run python packages/crypts-and-commits/tools/mutant_check.py`:
   - `baseline MODULE [--full]`
   - `check MODULE --old TEXT --new TEXT [--full]`
2. **Make the copy** in a new system temporary directory for each invocation, keeping the repository layout. Copy only the root `pyproject.toml` (pytest settings) and, from `packages/crypts-and-commits`, `src`, `tests`, `tools`, `pyproject.toml` and `README.md`. Skip caches. No sourcebook content is copied. Remove the directory at the end, and report a failure to remove it.
3. **Validate and apply the mutation** in the copy only, with the refusals listed in Requirements.
4. **Run the tests** with the current interpreter, the copy as working directory, the copied `src` first on `PYTHONPATH`, inherited `PYTEST_ADDOPTS` removed, and bytecode and pytest caches off. A small pytest plugin written into the temporary directory checks, in every test process and before tests are collected, where `cac` and the target module would load from. It uses `importlib.util.find_spec`, which does not run the target module, so a mutation that breaks the module's import is reported as `broken` and not as a script error, and the check works in parts that never import the target. A wrong location stops the process with an exit code pytest does not use.
5. **Split the full suite** by test file into parts balanced by file size. Use half the logical processors, at most eight, so a run does not take over the machine. Give each part a time limit and end its whole process tree when it expires.
6. **Classify the result** from pytest's exit codes: 0 for every part is `survived` and 1 is `killed`. Every other code is `broken`, including 2 (collection error), 3 (internal error), 4 (usage error, which a failing `conftest.py` import also gives) and 5 (no tests collected). The one exception is the plugin's wrong-location code, which is a script error. For the full suite, any `broken` or `timeout` part takes precedence over `killed`, and `killed` over `survived`, so an incomplete run is never reported as a clean result.
7. **Report** one JSON object: module, scope, result, counts of passed, failed and skipped tests, failing tests, elapsed seconds, and short output for `broken` and `timeout`. Exit 0 whenever a result was classified, and nonzero with a clear message for refused input or a script error.
8. **Add tests** in `packages/crypts-and-commits/tests/tools/test_mutant_check.py`, loading the script by path. Use tiny fixture packages, not the real suite, so the tests stay fast and a full-suite check never starts another one. Cover all four results; exit codes 2 and 4 as `broken`; a target whose import raises; each refusal; a wrong import location; skipped-test counts; splitting and precedence; removal of the temporary directory; and an unchanged source tree.
9. **Document it** with one entry in the Tooling section of `CLAUDE.md`.

No packaged guide, `tool-reference.md` or skill template changes: the script is not a `cac` or MCP command and changes no framework behavior or procedure, so `cli-mcp-parity` and `workflow-doc-source-of-truth` need no update. The wanderer's definition and the permission entry belong to the next encounter. Modules without a matching test file, such as `boss_provenance.py`, stay out of the script's reach, and that encounter should say so.

## Verification

- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format .` are clean.
- `baseline rumor` and `baseline rumor --full` both report `survived`, and the full run's test count matches `uv run pytest packages/crypts-and-commits/tests -q`.
- Against the real `rumor.py`: removing a guard that `test_rumor.py` covers reports `killed` and names the failing tests; changing only a comment or docstring reports `survived` in both scopes; and raising an error at import reports `broken`.
- A full-suite check finishes in about a minute on the development machine. Record the measured time.
- The checkout is unchanged by these checks: hashes of every file under `packages/crypts-and-commits` and of the root `pyproject.toml` match before and after, and so does `git status --porcelain --ignored`. No temporary directory is left behind.
- `uv build --package crypts-and-commits`, written to a temporary output directory, produces a wheel that does not contain the script.

Limits: the checks run on Windows only. The first real use by a wanderer comes later in the campaign.

## Log

### Review - 2026-12-22T05:35:18Z - John Hoff

Independent review: PASS-WITH-NOTES. The Plan is consistent with all applicable lore: clean-tests-and-lint is covered in Verification; cli-mcp-parity and workflow-doc-source-of-truth are addressed with an explicit, sound justification (a repository-only script outside `src/cac`, with no command, contract or procedure change); console-best-practices and skills-authored-only-in-templates are not engaged. It matches the four cited c019 rulings, and limiting the full suite to the crypts-and-commits tests resolves the earlier rejection. Notes for implementation: (1) report `killed` only when pytest reported at least one failed or errored test, because exit code 1 also occurs when pytest is missing or a test process exits early, and test this; (2) count and list setup errors, and decide how an errors-only run is classified; (3) handle or document `--old`/`--new` values that begin with a dash, and test multi-line and quoted text; (4) set and document default time limits; (5) have the next encounter require a passing baseline for each scope before trusting `killed`; (6) `tests/tools/` is an accepted exception to tests mirroring `src/cac/`. Trial figures were not independently reproduced. Recommendation: PROCEED, since the notes refine the implementation within the stated Requirements and need no change of scope or approach.

### Message - 2026-12-22T05:35:21Z - John Hoff

Planned responses to the review notes, all handled during execution: (1) `killed` requires exit code 1 and at least one failed or errored test reported by pytest; exit code 1 without one is `broken`, with a test. This refines Plan step 6. (2) Errors are counted and listed separately from failures. An errors-only run whose tests were collected (a fixture raised) is `killed`, because the suite did notice the mutation; collection errors stay `broken`. (3) Accept values that begin with a dash through the `--old=TEXT` / `--new=TEXT` form, document it in the script's help, and test dash-leading, multi-line and quoted text. (4) Default time limits: 120 seconds for the matching test file and 300 seconds for each full-suite part, documented and tested with short overrides; adjust if measurements call for it. (5) Carry into the next encounter: the wanderer runs a passing `baseline` for each scope before it trusts a `killed` result. (6) No action: `tests/tools/` is an accepted exception. Also: keep the script and its tests compatible with Python 3.11, because nox runs this test directory on 3.11 to 3.14.

### Opened - 2026-12-22T05:42:16Z - John Hoff

Developer approved opening after the PASS-WITH-NOTES review.

### Message - 2026-12-22T06:11:46Z - John Hoff

Implementation finished and verified on Windows with Python 3.14.

Deviations from the Plan:
- Step 4 said to turn bytecode caches off. They stay on inside the copy: with them off, a full check took 100 to 126 seconds; with them on it takes about 41, and a one-module check drops from 17 seconds to 3. Stale bytecode cannot hide a mutation, because the copy starts with no caches and is mutated before any test process starts; a test covers this.
- Auto-loading of third-party pytest plugins is off. The package's tests need none, and loading them doubled pytest's startup time.
- pytest's temporary files go into the check's own temporary directory, so they are removed with it.
- A `--timeout SECONDS` option overrides the default limits of 120 seconds (one module) and 300 seconds (each full-suite part).

Verification:
- All 2,109 tests pass (2,076 in crypts-and-commits, 33 in demo-api), run as seven parallel parts rather than one `uv run pytest -q` process. The only warnings are the two known phase-guide size warnings. `ruff check .` and `ruff format .` are clean.
- `baseline rumor` and `baseline rumor --full` report `survived`; the full run's 2,076 tests match the package's count.
- On the real rumor.py: removing the open-status guard from `update_rumor` is `killed` by two named tests, a docstring change is `survived` in both scopes, and an error at import is `broken`.
- Full checks took 41.5 and 41.7 seconds.
- File hashes and `git status --porcelain --ignored` matched before and after the checks, and no temporary directory was left.
- The built wheel does not contain the script.

### Completed - 2026-12-22T06:15:25Z - John Hoff

Developer confirmed completion after the verification report. The mutant check script, its 51 tests and the CLAUDE.md entry are in place. A full check takes about 42 seconds and a one-module check about 3. The script's tests also pass on Python 3.11. Limits: checked on Windows only, and not yet used by a wanderer.
