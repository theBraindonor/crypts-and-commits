---
archived: false
campaign: c012-review-and-sqlite
created_by: John Hoff
created_on: '2026-12-20T02:39:55Z'
depends_on: []
name: b019-close-sqlite-connections
status: vanquished
summary: 'Close every sqlite3 connection deterministically (contextlib.closing or
  explicit close) in the search index, index snapshot, recovery paths and tests, so
  the ~276 `ResourceWarning: unclosed database` warnings seen on Python 3.14 disappear;
  optionally make ResourceWarning an error in pytest to stop regressions. From r019.'
updated_by: John Hoff
updated_on: '2026-12-20T04:11:38Z'
---

# b019 Close sqlite connections

## Goal

Every `sqlite3.Connection` opened by `cac` (and by its tests) is closed deterministically, so the test suite runs on Python 3.14 without `ResourceWarning: unclosed database in <sqlite3.Connection ...>`.

## Rationale

After c010/e001 moved development to Python 3.14, `uv run pytest --cov --cov-report=html -q` reported 276 warnings, sampled as unclosed sqlite connections from the search index. Since Python 3.13, CPython warns when a connection is garbage-collected without being closed. `with sqlite3.connect(...) as conn:` only commits or rolls back; it does not close, so code can look correct and still leak. Unclosed connections can hold file locks on Windows (affecting index rebuilds and temp-directory cleanup) and bury real warnings. Tests pass today, so this is not urgent. (Promoted from r019-close-sqlite-connections.)

## Likely touch points

- `core/search_index.py`, `core/index_snapshot.py`, `core/recovery.py` and any other module that opens sqlite connections.
- Tests that open connections directly.
- Root `[tool.pytest.ini_options]` if `filterwarnings` is tightened.
- CHANGELOG.

## Success conditions

- No `ResourceWarning` for unclosed sqlite connections in `uv run pytest -q` on Python 3.14.
- Connections are closed via `contextlib.closing(...)`, explicit `close()` in `finally`, or an equivalent helper - not left to garbage collection.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

- Should `ResourceWarning` become a test error (`filterwarnings = ["error::ResourceWarning"]`) once the leaks are fixed, and does that hold across the 3.11-3.14 nox sessions?
- Are any remaining warnings in the count from other sources (non-sqlite), and are they in or out of scope?
