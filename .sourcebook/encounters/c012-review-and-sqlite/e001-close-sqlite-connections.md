---
archived: false
campaign: c012-review-and-sqlite
created_by: John Hoff
created_on: '2026-12-20T03:33:41Z'
depends_on: []
kind: scripted
name: e001-close-sqlite-connections
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T03:47:29Z'
---

## Requirements

Complete b019. Close every SQLite connection owned by CAC and its tests deterministically, including when an operation raises after opening a connection. Preserve existing commit and rollback behavior, freshness checks, search results, and scoped recovery. On Python 3.14 the full pytest run must emit no unclosed SQLite connection warnings. Report unrelated warnings separately. Keep the current pytest warning policy for this fix and record any proposed repository-wide escalation for a separate decision.

## Rationale

A sqlite3.Connection context manager handles transactions and leaves the connection open. The warning report after the Python 3.14 migration identified unclosed databases, which can retain database handles on Windows and obscure other warnings. The search index already closes several connections explicitly, but initialization can fail before handing a connection to its caller. Recovery and several tests use a transaction context alone. The snapshot code receives borrowed connections, so their owners retain responsibility for closing them.

## Plan

1. Capture the Python 3.14 warning baseline with pytest. Inventory SQLite callers in packages/crypts-and-commits/src/cac and packages/crypts-and-commits/tests, separating connections already closed correctly from gaps in ownership.
2. In core/search_index.py, ensure _connect closes its connection when initialization or its initial commit fails before ownership transfers. Preserve existing caller cleanup, WAL and busy-timeout behavior, and original error propagation. Check the rebuild, incremental update/delete, count, status and search owners. In core/recovery.py, close capture and restore connections, retaining restore's transaction context inside the close scope so a successful return commits and an exception rolls back before close. Keep core/index_snapshot.py's borrowed-connection behavior.
3. Close raw connection handles in tests/core/test_boss_record.py, test_campaign_bosses.py, test_coupling.py, test_index_snapshot.py, test_recovery.py, and test_search_index.py where needed. Preserve commits used to make fixture writes visible and the lifetime of any connection used to hold a lock. Add a focused test in test_search_index.py that forces index connection setup to fail after opening and verifies the owned handle is closed.
4. Add a short fix entry to docs/CHANGELOG.md. Connection ownership is internal and this fix preserves documented workflow procedures, lifecycle transitions, guards, and CLI and MCP contracts. The owning guides, their mirrors, and the tool reference therefore need no updates.

## Verification

- Run the six affected core test modules first. Confirm connection setup failure closes the handle and existing tests still cover rebuild, lock handling, staleness, incremental updates and rollback.
- Require the full suite to pass. On Python 3.14, run `uv run pytest -q -W always::ResourceWarning` for both the baseline and final check. Confirm that the baseline exposes the reported SQLite warnings, or investigate why they are absent before interpreting the final result. Check both direct ResourceWarning output and pytest's unraisable exception warning output for unclosed SQLite connections. Require zero such warnings after the fix and report any remaining warnings by source. Inspect the root pyproject.toml pytest configuration if warning visibility differs from expectations.
- Require `uv run ruff check .` to report zero repository-wide lint errors and `uv run ruff format --check .` to report no remaining formatting diffs before verification is complete.

## Log

### Review - 2026-12-20T03:39:00Z - John Hoff

PASS-WITH-NOTES. The plan addresses the search index connection leak before ownership transfers, preserves recovery commit and rollback ordering, and keeps borrowed snapshot connections under caller ownership. The implementation scope is consistent with CLI/MCP parity, console, and skill lore, and the plan explicitly justifies why the workflow guides and tool reference need no updates. During verification, run the canonical `uv run pytest -q` alongside the Python 3.14 warning runs, check both warning channels for unclosed SQLite connections, and apply any Ruff formatting fixes before the final check.

### Message - 2026-12-20T03:46:57Z - John Hoff

Implemented deterministic SQLite connection cleanup for search-index setup failures, recovery, and test-owned handles while retaining transaction ordering. Added a regression test that forces schema setup to fail and confirms the connection is closed. Python 3.14 baseline: 1,836 passed with 276 unclosed SQLite connection warnings. Final targeted run: 266 passed. Final full runs, standard and with -W always::ResourceWarning: 1,837 passed each with no warnings. Repository-wide Ruff lint and formatting checks and git diff --check passed. The pytest warning policy was not changed.

### Completed - 2026-12-20T03:47:29Z - John Hoff

Developer confirmed completion after verification. Both full Python 3.14 pytest runs passed (1,837 tests each) with zero warnings, compared with 276 unclosed SQLite connection warnings at baseline. Repository-wide Ruff lint and format checks passed.
