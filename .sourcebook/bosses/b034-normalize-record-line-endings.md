---
archived: false
campaign: c027-line-endings-and-test-gaps
created_by: John Hoff
created_on: '2026-12-23T04:16:21Z'
depends_on: []
name: b034-normalize-record-line-endings
status: vanquished
summary: 'Fix r036: on Windows, a record body supplied with CRLF line endings is stored
  with an extra carriage return and reads back with a blank line after every line.
  Normalize line endings once in the shared record write path, so every record type
  is covered through both MCP and the CLI. Preferred for 0.5.0.'
updated_by: John Hoff
updated_on: '2026-12-23T04:52:07Z'
---

# b034 Normalize record line endings

## Goal

A record body supplied with CRLF line endings is stored and read back with the same lines as the same text with LF endings, for every record type, through both MCP and the CLI.

## Rationale

On Windows, `cac region update NAME --summary S --body-file f.md` with a CRLF file stores `\r\r\n` for each line. It then reads back with a blank line after every line, which breaks Markdown lists, tables and paragraphs. CRLF files are common on Windows, and `--body-file` is the documented CLI fallback for supplying a body.

## Cause

Checked in the code during planning on 2026-12-22:

- `resolve_body_input` in `cli/common.py` opens the file with `newline=""`, which keeps `\r\n`.
- `write_post` in `core/frontmatter_utils.py` calls `Path.write_text`, which on Windows turns each `\n` into `\r\n`, so `\r\n` becomes `\r\r\n`.
- Reading a record turns `\r\r\n` into two line breaks. This was confirmed by running it.

## Approach

Normalize line endings in the body to `\n` once, in `write_post`, before the file is written and before the search index is updated. That keeps the rule in `core`, where both interfaces share it. `set_memory` in `core/wanderer.py` already normalizes its own text and must keep working.

## Decisions (planning 2026-12-22)

- **Lone `\r`:** normalize it to `\n` as well as `\r\n`. Reading a record already turns a lone `\r` into a line break (confirmed by running it), so this keeps the stored and indexed text the same as what is read back.
- **The other write path needs no fix:** `_write_boss` in `core/coupling.py` does not use `write_post`. It copies the boss's existing body bytes unchanged and rewrites only the frontmatter, so it cannot introduce the extra carriage return.

## Settle in encounter design

- Whether other text that reaches a record needs the same treatment: summaries and other frontmatter values, and messages added to a `## Log` section.
- How to test this on every platform, since the doubling happens only on Windows.

## Success conditions

- The same body supplied with CRLF and with LF gives the same stored file, the same body when read back and the same indexed text. A lone `\r` is stored as a line break.
- Tests cover this through `core` and through `--body-file`, and fail without the fix.
- LF input behaves as it does today.
- The changelog's unreleased notes mention the fix.
- `uv run pytest -q` passes and ruff is clean.

## Out of scope

- Repairing records already damaged this way. Re-saving the body with the fix in place corrects one only if the text being saved no longer has the extra blank lines.
- Changing the line endings of files that CAC writes outside the sourcebook.

## Timing

Preferred before the 0.5.0 release.

## Open questions

None at goal level.
