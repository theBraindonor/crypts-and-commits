---
archived: true
created_by: John Hoff
created_on: '2026-12-23T03:50:30Z'
name: mutation-testing-20261223T035030Z
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
updated_by: John Hoff
updated_on: '2026-12-23T04:08:49Z'
wanderer: mutation-testing
---

# Travel: mutation-testing-20261223T035030Z

## Log

### Started - 2026-12-23T03:50:30Z - John Hoff

Started mutation-testing at 3277d4d. Module: campaign_bosses. The developer named no module; earlier travels covered rumor, referrers and recovery, so campaign_bosses was chosen as an eligible, uncovered, small module (48 lines). The smaller uncovered modules (skills, git_utils, paths) were passed over because campaign_bosses validates and stores which bosses a campaign owns.

### Progress - 2026-12-23T03:52:07Z - John Hoff

Baselines for campaign_bosses: module scope survived (71 passed, 22.0 s); full scope survived (2196 passed, 8 parts, 52.1 s).

### Progress - 2026-12-23T03:58:33Z - John Hoff

Focused checks of 19 mutants, each its own command, in parallel batches of 3 to 6 (each finished in 16-21 s, far below the time limit): 11 killed, 8 survived, 0 broken, 0 timeout, none refused. Stopped at 19 because no other worthwhile candidate was left.

Killed: #4 validate skips boss.validate_name; #5 validate duplicate guard -> False; #6 validate returns the list unsorted; #7 read conflicting boss/bosses guard -> False; #10 store keeps the legacy boss field; #11 resolve skips validating its input; #12 resolve merges duplicate references instead of refusing; #13 read returns stored bosses unvalidated; #14 read treats empty stored bosses as absent (`metadata.get("bosses")`); #15 read returns the legacy scalar unvalidated; #16 read skips validation for unsorted stored bosses (badly built: it was killed by the null-storage case, not by ordering, so #17 replaced it).

Survived, all judged noticeable; to be repeated with --full: #1 order compares numbers as text (`int(match[2])` -> `match[2]`); #2 order puts unnumbered names first (`(1, 0, name)` -> `(-1, 0, name)`); #3 validate list guard rejects only None; #8 read conflict guard only when both fields are nonempty; #9 read treats an empty legacy scalar as no boss; #17 read validates stored bosses but returns them in stored order; #18 validate accepts any text as a boss name; #19 order drops the name tie-break for equal numbers.

### Progress - 2026-12-23T04:08:18Z - John Hoff

Full-suite repeats, one at a time: #1, #2, #3, #8, #9, #17, #18 and #19 all survived (2196 passed each, 45-121 s) and are findings.

Duplicate check: archive-inclusive quest searches for "bosses", "order", "membership", "legacy" and "campaign_bosses" found no quest about these gaps. The nearest are q012 (order of the archive-inclusive rumor list) and q013/q023 (restamping hidden by a frozen clock), all promoted and about other behavior. No duplicates.

Grouping: #1, #2, #19 -> q030; #17 -> q031; #3, #8, #9, #18 -> q032.

### Progress - 2026-12-23T04:08:49Z - John Hoff

Run summary. Module covered: campaign_bosses. Mutants tried: 19. Focused checks: 11 killed, 8 survived, 0 broken, 0 timeout. The full suite confirmed all 8 survivors as findings. Quests offered: q030 to q032 (three). Duplicates found: none. No cleanup errors, and nothing outside the travel, the quests and the wanderer's memory changed. Memory saved for the first time. Side observations: none. Left undone: the suggested tests come from reading the code and were not run.
