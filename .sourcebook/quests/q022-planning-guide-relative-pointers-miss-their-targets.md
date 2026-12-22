---
archived: false
boss: b029-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-22T20:58:41Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: renumbered from q016 after a collision between parallel
    wanderer runs, then promoted to b029.'
  'on': '2026-12-22T21:50:56Z'
name: q022-planning-guide-relative-pointers-miss-their-targets
origin: documentation-consistency wanderer run documentation-consistency-20261222T205650Z
  at e2f3f96
resolution: 'Planning 2026-12-22: renumbered from q016 after a collision between parallel
  wanderer runs, then promoted to b029.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: documentation-consistency-20261222T205650Z
status: promoted
summary: Two relative pointers in planning-workflow.md do not match its layout. Roadmap
  adoption cites the "post-draft locks above", but those rules come about 100 lines
  later. Ownership says the wanderer skill never relaxes "the gates above", but the
  encounter gates are defined only in the Development Workflow.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:56Z'
wanderer: documentation-consistency
---

# Planning guide's relative pointers miss their targets

Paths are under `packages/crypts-and-commits/src/cac/core/templates/docs/`. Line numbers are at e2f3f96.

## Conflicting statements

**1. "locks above"**

- `planning-workflow.md` L234-236 ("Roadmap adoption"): "make it available and adopt it with campaign_adopt_bosses; the draft-only replacement and post-draft **locks above** still apply."
- `planning-workflow.md` L352-358 ("Promotion and campaign coupling"): the replacement and locking rules are stated here, about 100 lines below. Nothing above L234 describes them.

**2. "gates above"**

- `planning-workflow.md` L524-527 ("Ownership"): the wanderer procedure "never relaxes the **gates above**."
- `development-workflow.md` L321 ("Explicit user gates"): the three encounter gates are defined here. The planning guide has no gates section; it links to this one at L540, after the pointer.

The second sentence is shared text. It is correct in `development-workflow.md` L541-544, where the gates do come first, and became inaccurate when mirrored into the planning guide.

## Impact

Low: wording only, no rule conflicts. A reader of the planning guide alone cannot find either target by looking up the page.

## Owner

- The adoption pointer belongs to `planning-workflow.md`, which owns roadmap adoption. The locks it refers to are owned by `development-workflow.md`.
- For the gates, `development-workflow.md` is primary.

Naming the section instead of its direction would fix both, for example "the membership rules in 'Promotion and campaign coupling'" and "the encounter gates". The second wording also works unchanged in both guides, which keeps the mirror identical.

## Test gap

No test in `tests/core/test_docs.py` or `tests/core/test_skills.py` checks relative pointers in the phase guides.
