---
archived: true
created_by: John Hoff
created_on: '2026-12-23T03:50:51Z'
name: documentation-consistency-20261223T035051Z
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
updated_by: John Hoff
updated_on: '2026-12-23T03:52:06Z'
wanderer: documentation-consistency
---

# Travel: documentation-consistency-20261223T035051Z

## Log

### Started - 2026-12-23T03:50:51Z - John Hoff

Started run at 3277d4d. The branch was already level with origin/main. No open pull request from this branch, no commits the merge target lacks, and no memory from a previous run.

### Progress - 2026-12-23T03:52:01Z - John Hoff

Read both phase guides and the Wanderer Guide in full, reviewed every diff hunk between the two phase guides and between the Claude and Codex wanderer templates, and compared the templates with the guide. Text shared by the phase guides is identical apart from phase-specific sections. The templates differ only in host-specific text (tool names, pre-approval, session start). The new memory rules agree across the guide, both templates and the phase guides. The findings of q001-q003, q020-q022 and q028 no longer reproduce, and tests in test_skills.py now pin the corrected wording. No new inconsistency found.

### Progress - 2026-12-23T03:52:01Z - John Hoff

Side observations, not offered as quests because they are omissions rather than conflicting statements. (1) No text says what happens to the records of a run that stops after its travel starts but before publishing. The guide and both templates say to log why and report, which leaves the travel and any quests uncommitted; the next run then stops on uncommitted changes. The guide's recovery text ("Merge commits only") covers unintegrated commits, not uncommitted records. Derived from the text, not executed. (2) The primary-home lists that open both phase guides do not mention collision checks, while the Wanderer Guide and workflow-doc-source-of-truth name planning as their primary home. Archive-inclusive searches for "uncommitted" and "stopped run" (all types) and "primary home" (quests) found no record covering either.

### Progress - 2026-12-23T03:52:06Z - John Hoff

Run complete. Quests offered: none, because no new inconsistency was found. Duplicates found: none. Memory: saved for the first time. Cleanup: nothing to restore; only this travel and the wanderer's memory changed. Third side observation: the phase guides are close to their 40,000-character budget (planning 39,778, development 39,708, counted without carriage returns). Not run: the test suite (tests were only read). Not covered: tool-reference.md, migration-guide.md and the other skill templates, which are outside this wanderer's Process; branching-guide.md was read only where it mentions wanderers.
