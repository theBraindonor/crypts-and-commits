---
archived: false
campaign: c027-line-endings-and-test-gaps
created_by: John Hoff
created_on: '2026-12-23T04:24:50Z'
depends_on: []
kind: scripted
name: e001-normalize-record-line-endings
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T04:38:35Z'
---

# e001 Normalize record line endings

Paths starting with `src/` or `tests/` are under `packages/crypts-and-commits/`.

## Requirements

1. A record body supplied with `\r\n` or lone `\r` line endings produces the same stored file, the same body when read back and the same indexed text as that body with `\n`.
2. This holds for every record type, through `core`, MCP and the CLI, including `--body-file`, and for messages appended to a record's log.
3. An edit that preserves a campaign's recorded log is accepted whichever of the three line endings it uses.
4. A body that already uses `\n` is stored exactly as today.
5. The tool reference and the changelog describe the behavior.

Out of scope: summaries and other frontmatter values, records already damaged, `set_memory`, and files that CAC writes outside the sourcebook.

## Rationale

On Windows, a body loaded from a CRLF file reads back with a blank line after every line (b034, r036). `write_post` in `src/cac/core/frontmatter_utils.py` calls `Path.write_text`, which turns the `\n` in each `\r\n` into `\r\n` again and stores `\r\r\n`. Reading then sees two line breaks.

Design choices, based on a probe in a temporary sourcebook on Windows and on reading the code:

- **Fix it in `write_post`.** All new record text goes through it except what `_write_boss` in `src/cac/core/coupling.py` writes. That function copies a boss's existing body bytes and rewrites only the frontmatter, so it cannot introduce the problem. `Recovery` in `src/cac/core/recovery.py` also writes record files, but only restores their original bytes after a failure.
- **Change `post.content` itself, not only the text written.** `write_post` passes the same post to the search index, and several operations return that post's body to the caller. All three then agree with what is stored.
- **Use the same rule in the campaign log check.** `update_campaign` in `src/cac/core/campaign.py` refuses an edit that drops a recorded log. It compares the supplied body before `write_post` runs, and converts only `\r\n`. An edit with lone `\r` that preserves the log is therefore refused, as the first independent review showed. A search of `src/cac` found no other check that compares a supplied body before it is written.
- **Log messages need nothing extra.** They are appended to the body before `write_post` runs. The probe showed the same damage in a campaign's completion message, so a test covers it.
- **Leave frontmatter values alone.** The probe stored a summary and an origin containing `\r\n`. YAML escaped them and they read back unchanged, with no added blank lines. Changing them would alter behavior that is not broken.
- **Convert a lone `\r` too.** Reading already treats it as a line break, so this keeps the stored and indexed text the same as what is read back.
- **Leave `resolve_body_input` alone.** It passes the file's text on unchanged, and an existing test relies on that. Normalizing there would miss MCP and direct `core` callers.
- **Leave `set_memory` alone.** A memory is a frontmatter value with its own tested rule.

## Plan

1. **Core.**
   - In `src/cac/core/frontmatter_utils.py`, add `normalize_line_endings(text: str) -> str`, returning `text.replace("\r\n", "\n").replace("\r", "\n")`.
   - Make `post.content = normalize_line_endings(post.content)` the first line of `write_post`.
   - In `update_campaign` in `src/cac/core/campaign.py`, compare the recorded log with `frontmatter_utils.normalize_line_endings(body)` instead of `body.replace("\r\n", "\n")`. The rest of the check stays the same.
2. **Core tests**, in `tests/core/test_frontmatter_utils.py`:
   - `normalize_line_endings` handles `\r\n`, lone `\r`, mixed endings and text that needs no change.
   - Write a record with an `\n` body and keep its bytes. Write it again with `\r\n`, then with lone `\r`, under the same fixed clock and user. The bytes match each time. This comparison fails without the fix on every platform, because the stored bytes differ even where nothing is doubled.
   - With a built index, the indexed text of a CRLF body has no `\r` and is unchanged after a rebuild.
   - A summary containing `\r\n` still reads back unchanged.
   - A multi-line CRLF message appended to a log gives the same bytes as the `\n` message.
   - A parametrized test creates each record type that takes a body (world, lore, region, boss, campaign, encounter, rumor, quest, ruling and wanderer) through its own `core` function with a CRLF body, and appends a CRLF travel entry. Each reads back with the lines intact.
3. **Campaign log check test**, in `tests/core/test_campaign.py`: complete and reactivate a campaign whose recorded log has several lines. Submit its body again with an edit to the tactics, once with each of `\n`, `\r\n` and lone `\r`. Each is accepted and stored with the log intact. With each line ending, a body that drops the log is still refused and the file is unchanged.
4. **CLI tests**, in `tests/cli/test_common.py`: use the existing `body_command` fixture, which covers create and update for lore, region, campaign, encounter and boss, plus `world set-body`, to supply a CRLF file through `--body-file`. The body reads back with the lines intact and the source file is unchanged.
5. **MCP test**, in `tests/mcp/test_region.py`: `region_create` and `region_update` with a CRLF body, then `region_get`, return the lines intact.
6. **Docs.**
   - `src/cac/core/templates/docs/tool-reference.md`, "CLI body input": a body file is still read with its newlines preserved. Add that when a record is stored, through MCP or the CLI, Windows line endings and lone carriage returns in its body become plain line breaks, and that frontmatter values such as summaries are not changed this way.
   - `docs/CHANGELOG.md`, `[Unreleased]`: describe the fix under the existing "Fixed" heading.
   - No phase guide, Wanderer Guide or skill template changes. The campaign log check still protects the same log and only accepts one more line ending, so no lifecycle, guard or procedure text becomes inaccurate, and the developer does not need to redeploy anything. No MCP description or CLI help text states how line endings are stored.

## Verification

- `uv run pytest -q` passes, `uv run ruff check .` reports nothing and `uv run ruff format .` changes nothing.
- The new tests fail without the fix. Run `mutant_check.py check` with exactly these mutations, and confirm each is killed by the intended tests:
  - `frontmatter_utils`: `post.content = normalize_line_endings(post.content)` becomes `post.content = post.content`
  - `frontmatter_utils`: `text.replace("\r\n", "\n").replace("\r", "\n")` becomes `text.replace("\r\n", "\n")`
  - `frontmatter_utils`: `text.replace("\r\n", "\n").replace("\r", "\n")` becomes `text.replace("\r", "\n")`
  - `campaign`: `frontmatter_utils.normalize_line_endings(body)` becomes `body.replace("\r\n", "\n")`
- In a temporary sourcebook created through `core`, never by bootstrap, repeat r036's case with the CLI: `cac region update` with a CRLF `--body-file`. The stored file has no `\r\r\n` and the body reads back without added blank lines.
- A search of `src/cac` confirms that `write_post` and `_write_boss` are still the only functions that write new record text. `Recovery` only restores original bytes.

Limits: the checks run on Windows only. The byte comparison is designed to fail without the fix on other platforms too, but that is not run here.

## Log

### Review - 2026-12-23T04:31:19Z - John Hoff

PASS-WITH-NOTES. Independent review against all five applicable lore items (clean-tests-and-lint, cli-mcp-parity, console-best-practices, skills-authored-only-in-templates, workflow-doc-source-of-truth) found no conflicts. The fix belongs in core's `write_post`, so MCP and the CLI both get it without wrapper changes. The reviewer confirmed from the code that `write_post` is the only path for new record text apart from `_write_boss`, which copies existing body bytes, and that the campaign log check converts only CRLF today. The CRLF damage and the lone-CR reading behavior were reproduced on Windows. The tool reference is updated, and leaving the phase guides and skills unchanged is justified. The tests and four named mutations are specific and suit the tool. Non-blocking notes: make the tool-reference rule easy to find for MCP readers rather than only under "CLI body input"; say that it also covers appended log messages; MCP coverage is region only, relying on thin wrappers; and consider one CRLF case for `boss_record`, campaign creation with bosses or `boss_assign_campaign`. Not verified: the suite was not run, and non-Windows behavior will not be run. Recommendation: PROCEED, because the notes are small wording and coverage refinements that fit within the existing plan.

This was the second independent review. The first returned PASS-WITH-NOTES with REVISE, and its three findings were addressed in the draft before this one.

### Message - 2026-12-23T04:31:21Z - John Hoff

Proposed responses to the second review's notes, to carry out during execution in addition to the Plan:

1. In `tool-reference.md`, state the storage rule in its own short entry under "Shared conventions", so that it plainly covers MCP and the CLI. "CLI body input" keeps saying that a file is read with its newlines preserved, and points to that entry.
2. That entry also names messages appended to a record's log.
3. No further MCP tests. The MCP tools are thin wrappers over the same `core` functions, and the core test covers every record type.
4. Add CRLF cases to the parametrized core test for `boss.record_boss`, campaign creation with bosses and `boss.assign_campaign`.

### Opened - 2026-12-23T04:32:00Z - John Hoff

Developer approved opening on 2026-12-22.

### Message - 2026-12-23T04:38:14Z - John Hoff

Verification results (2026-12-22, Windows):

- All 2,270 collected tests pass, run in eight parts. `ruff check .` reports nothing and `ruff format` changes nothing.
- All four planned mutations were killed by the intended tests. In `frontmatter_utils`: no normalization (20 failing tests), `\r\n` only (5) and lone `\r` only (18). In `campaign`: the old conversion (1 failing test, the lone `\r` case).
- r036's case, repeated through the CLI in a temporary sourcebook created through `core`: `cac region update` with a CRLF `--body-file` stored no `\r\r\n`, and the body read back as `one\ntwo\nthree`.
- `write_post` and `_write_boss` are still the only functions that write new record text. `Recovery` only restores original bytes.

The four review responses were carried out: "Line endings in stored text" is its own entry in the tool reference and names log messages, "CLI body input" points to it, no further MCP tests were added, and the core test covers a recorded boss, a campaign created with bosses and an assigned campaign.

### Completed - 2026-12-23T04:38:35Z - John Hoff

Developer confirmed completion on 2026-12-22 after reviewing the verification results.
