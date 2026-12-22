---
archived: false
boss: b023-wanderer-guidance-consistency
created_by: John Hoff
created_on: '2026-12-21T18:21:15Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-21: promoted to new boss b023, which aligns the wanderer
    guidance.'
  'on': '2026-12-21T23:55:38Z'
name: q003-wanderer-skills-add-undefined-squash-stop
origin: documentation-consistency wanderer run documentation-consistency-20261221T181929Z
  at c775da9
resolution: 'Planning 2026-12-21: promoted to new boss b023, which aligns the wanderer
  guidance.'
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T181929Z
status: promoted
summary: Both wanderer skill templates tell a run to "stop and report" after a squashed
  or rebased predecessor PR, but the Wanderer Guide's Stop conditions list has no
  such entry and its Merge commits only section says the sync may silently bring back
  a renumbered quest - so the run has no defined way to detect the case.
updated_by: John Hoff
updated_on: '2026-12-21T23:55:38Z'
wanderer: documentation-consistency
---

# Wanderer skills add a squash/rebase stop the guide does not define

## Conflicting statements

**Skill templates** - `packages/crypts-and-commits/src/cac/core/templates/skills/claude/wanderer/SKILL.md` ~L166-169 and `skills/codex/wanderer/SKILL.md` ~L165-168 (Branch and integration, identical text): "Wanderer pull requests are merged with a merge commit, never squashed or rebased. If one was squashed or rebased anyway, the next sync may conflict or bring back a renumbered quest; **stop and report**, because recovery (resetting the branch and force-pushing or deleting the remote branch) is developer-run."

**Owner** - `packages/crypts-and-commits/src/cac/core/templates/docs/wanderer-guide.md`:

- L67-82 (Stop conditions): no entry for a squashed or rebased predecessor; the closest is "synchronizing from the merge target conflicts (abort the merge first)". The skills' own Stop conditions lists mirror this and also lack it.
- L202-216 (Merge commits only): after a squash or rebase "the next synchronization conflicts on a quest planning promoted, dismissed or archived, and **silently** brings back the old copy of a quest planning renumbered", and "recovery is developer-run **before the next run**". A run is never told how to recognize the non-conflicting case.

So the skills add a run-time stop condition that is absent from the owning guide's stop list and that the guide implies cannot be detected in its silent form.

## Owner

`wanderer-guide.md` owns wanderer stop conditions and the integration model; both templates mirror it. Resolve by either adding a detectable stop condition (and how to detect it, e.g. a squash-merged previous wanderer PR seen in `gh pr list --state merged`) to the guide and both skills' Stop conditions, or by rewording the skills to match the guide (developer recovers before the next run; a conflicting sync already stops).

## Test gap

`tests/core/test_skills.py` pins "merged with a merge commit, never squashed or rebased" and the guide's recovery phrases, but nothing ties the skills' "stop and report" to a guide stop condition.
