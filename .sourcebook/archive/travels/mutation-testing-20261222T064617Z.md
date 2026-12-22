---
archived: true
created_by: John Hoff
created_on: '2026-12-22T06:46:17Z'
name: mutation-testing-20261222T064617Z
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
updated_by: John Hoff
updated_on: '2026-12-22T07:03:58Z'
wanderer: mutation-testing
---

# Travel: mutation-testing-20261222T064617Z

## Log

### Started - 2026-12-22T06:46:17Z - John Hoff

Started mutation-testing at 9485380. Module: rumor, named by the developer in the run request.

### Progress - 2026-12-22T06:56:03Z - John Hoff

Baselines for rumor: module scope survived (47 passed); full scope survived (2076 passed, 8 parts, 56.6 s).

Focused checks of 20 mutants: 2 killed, 18 survived, 0 broken, 0 timeout, none refused.

Killed: #6 _editable, archived guard removed; #9 promote, campaign-ownership guard replaced by False.

Survived, to be repeated with --full: #1 rumor_path live/archive ambiguity guard -> False; #2 list_rumors overlap guard -> False; #3 _load accepts an archived-location record flagged unarchived; #4 _load accepts promoted without a boss; #5 _load accepts promoted with an empty boss; #7 promote keeps a whitespace-only message; #10 dismiss also allowed from promoted; #11 archive_rumor stamp_updated removed; #12 archive_rumor Recovery scope reduced to [path]; #14 renumber stamp_updated removed; #15 _names .md suffix filter removed; #16 _save stamp_updated removed; #18 get_payload keeps summary in metadata (pop -> get); #20 list_rumors sorted(live + archived) -> live + archived.

Survived, judged not findings and not repeated: #8 promote non-text message guard -> False (typed MCP/CLI inputs are always text; a wrong type still fails); #13 create_rumor inventory check removed (only matters when other, already damaged records exist, and the new record is still correct); #17 _set_fields text guard -> False (same reason as #8); #19 rumor_path world check removed (only matters when world.md is missing or damaged, and no record is changed by a lookup).

### Progress - 2026-12-22T07:03:53Z - John Hoff

Full-suite repeats, one at a time: #1, #2, #3, #4, #5, #7, #10, #11, #12, #14, #15, #16, #18 and #20 all survived (2076 passed each, 54-62 s). All 14 are findings, because each changes a guard, stored data, failure recovery or a listed/returned result.

Duplicate check: searches of all quests, archives included, for "rumor" and "mutation" had no hits; "test" matched only q001-q003, which concern documentation and skills. No duplicates.

Grouping: #1, #2 -> q004; #3, #4, #5 -> q005; #7 -> q006; #10 -> q007; #11, #14, #16 -> q008; #12 -> q009; #15 -> q010; #18 -> q011; #20 -> q012.

### Progress - 2026-12-22T07:03:58Z - John Hoff

Run summary. Module covered: rumor. Mutants tried: 20 (the limit): 2 killed, 18 survived, 0 broken, 0 timeout. Of the survivors, 14 were confirmed with the full suite and are findings; 4 were judged not to be. Quests offered: q004 to q012 (nine). Duplicates found: none. No cleanup errors, and nothing outside the travel and quests changed. Left undone: rumor may have further gaps beyond the 20-mutant limit.
