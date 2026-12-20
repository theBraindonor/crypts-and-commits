---
archived: false
boss: b019-close-sqlite-connections
created_by: John Hoff
created_on: '2026-12-19T23:55:47Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning session 2026-12-19: captured as proposed goal b019.'
  'on': '2026-12-20T02:39:58Z'
name: r019-close-sqlite-connections
origin: c010/e002 verification (agent observation), after c010/e001 moved development
  to Python 3.14
resolution: 'Planning session 2026-12-19: captured as proposed goal b019.'
status: promoted
summary: 'On Python 3.14 the test suite emits ResourceWarning: unclosed database in
  sqlite3.Connection (276 warnings under `uv run pytest --cov`), pointing at search-index
  connections that are never explicitly closed. Close them deterministically (context
  managers / explicit close) so the warnings disappear.'
updated_by: John Hoff
updated_on: '2026-12-20T02:39:58Z'
---

## Observation

After c010/e001 moved development to Python 3.14 (ruling c010-e001-python-3-14-dev-interpreter), `uv run pytest --cov --cov-report=html -q` reports `1795 passed, 276 warnings`. Sampling `tests/core/test_search_index.py` shows they are `ResourceWarning: unclosed database in <sqlite3.Connection ...>`. Since Python 3.13, CPython emits this warning when a `sqlite3.Connection` is garbage-collected without being closed, so the 3.11 environment never showed it.

Note that `with sqlite3.connect(...) as conn:` only commits or rolls back. It does not close the connection, so a code path can look correct and still leak.

## Suggestion

Audit where the search index (`core/search_index.py`, `core/index_snapshot.py`, recovery paths) and any tests open sqlite connections, and close them deterministically, e.g. with `contextlib.closing(...)` or an explicit `close()` in `finally`. Optionally, make `ResourceWarning` an error in pytest (`filterwarnings`) once the leaks are fixed, so they can't creep back.

## Why it matters

Unclosed connections can hold file locks on Windows, which can affect index rebuilds and temp-directory cleanup. The warnings also bury real warnings in test output. Tests pass today, so this is not urgent.
