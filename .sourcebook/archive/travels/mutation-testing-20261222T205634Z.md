---
archived: true
created_by: John Hoff
created_on: '2026-12-22T20:56:34Z'
name: mutation-testing-20261222T205634Z
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
updated_by: John Hoff
updated_on: '2026-12-22T21:07:15Z'
wanderer: mutation-testing
---

# Travel: mutation-testing-20261222T205634Z

## Log

### Started - 2026-12-22T20:56:34Z - John Hoff

Started mutation-testing at e2f3f96. Module: referrers. The developer named no module; the only earlier travel (mutation-testing-20261222T064617Z) covered rumor, so referrers was chosen as an eligible, uncovered, small module (84 lines) whose guards decide whether deletes leave dangling references.

### Progress - 2026-12-22T20:59:29Z - John Hoff

Baselines for referrers: module scope survived (10 passed); full scope survived (2148 passed, 8 parts, 51.9 s).

Focused checks of 15 mutants: 6 killed, 9 survived, 0 broken, 0 timeout, none refused. Stopped at 15 because no other worthwhile candidate was left.

Killed: #8 campaign_referrers include_archived=True -> False; #9 campaign_referrers world-exists guard -> True; #11 ensure_unreferenced `if referrers` -> `if len(referrers) > 1`; #12 campaign_referrers skips the archived encounter directory; #13 _sorted returns entries unsorted; #15 lore_referrers matches region lore by prefix.

Survived, all judged noticeable because each allows a delete that leaves dangling references, or refuses or breaks a valid delete; to be repeated with --full: #1 region_referrers `continue` -> `break` at a campaign with no encounter directory; #2 region_referrers ignores completed encounters; #3 region_referrers scans only the first live campaign; #4 region_referrers ignores disabled lore; #5 region_referrers ignores all wanderers; #6 region_referrers ignores enabled wanderers; #7 campaign_referrers counts rulings of any campaign; #10 lore_referrers world-exists guard removed; #14 region_referrers matches encounter regions by prefix.

### Progress - 2026-12-22T21:07:13Z - John Hoff

Full-suite repeats, one at a time: #1, #2, #3, #4, #6, #7 and #14 survived (2148 passed each, 41-46 s) and are findings. #5 (ignore all wanderers) was killed by 2 wanderer tests and #10 (missing-world guard in lore_referrers) by 4 lore and search-index tests, so neither is a finding.

Duplicate check: archive-inclusive quest searches for "referrers", "delete", "region" and "ruling" found no quest about the delete guards. No duplicates.

Grouping: #1, #3 -> q014; #2 -> q015; #4 -> q016; #6 -> q017; #7 -> q018; #14 -> q019.

### Progress - 2026-12-22T21:07:15Z - John Hoff

Run summary. Module covered: referrers. Mutants tried: 15. Focused checks: 6 killed, 9 survived, 0 broken, 0 timeout. Of the 9 survivors, the full suite killed 2 and confirmed 7 as findings. Quests offered: q014 to q019 (six). Duplicates found: none. No cleanup errors, and nothing outside the travel and quests changed. Left undone: q015 tried only the completed status, and q019 only the encounter check, so their neighbouring cases are noted as probable, not proven.
