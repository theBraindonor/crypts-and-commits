---
archived: false
boss: b034-normalize-record-line-endings
created_by: John Hoff
created_on: '2026-12-23T03:43:37Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-23T04:16:27Z'
name: r036-crlf-body-files-gain-blank-lines-on-windows
origin: c026/e001 verification, 2026-12-22 (assistant)
resolution: null
status: promoted
summary: On Windows, a record body supplied with CRLF line endings, such as through
  `--body-file`, is stored with an extra carriage return on each line. It then reads
  back with a blank line after every line. Found while testing wanderer memory; existing
  behavior for record bodies.
updated_by: John Hoff
updated_on: '2026-12-23T04:16:27Z'
---

# CRLF body files gain blank lines on Windows

## Observation

In a temporary sourcebook on Windows, `cac region update b --summary S --body-file f.md` was run with a file containing `one\r\ntwo\r\nthree\r\n`. The stored body was `one\r\r\ntwo\r\r\nthree\r\n`. A wanderer body `one\r\ntwo` passed directly to `core` read back as `one\n\ntwo`.

## Likely cause

From reading the code:

- `resolve_body_input` in `cli/common.py` reads the file with `newline=""`, which keeps `\r\n`.
- `write_post` in `core/frontmatter_utils.py` uses `Path.write_text`, which on Windows turns each `\n` into `\r\n`, so `\r\n` becomes `\r\r\n`.
- Reading treats the extra `\r` as its own line break.

## Impact

Each line gains a blank line, which breaks Markdown lists, tables and paragraphs. Saving the same CRLF text again gives the same result. Text with plain `\n` line endings is not affected, and MCP callers normally send that. Only Windows was tested.

## Things planning should consider

- Normalize line endings once in `write_post`, so every record type and both interfaces are covered.
- `core/wanderer.py::set_memory` already normalizes its own text (c026/e001), because frontmatter values keep `\r\n` as written.
- Whether any existing record was damaged this way.
