---
archived: false
boss: b021-release-0-5-0-readiness
created_by: John Hoff
created_on: '2026-12-20T01:21:57Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-20: promoted to new boss b021, bundled with the phase-guide
    release gate and budget work needed before 0.5.0.'
  'on': '2026-12-20T18:26:32Z'
name: r020-refresh-migration-guide-release-framing
origin: Developer (John Hoff), spotted while drafting c010/e004, 2026-12-19; Quickstart
  line added from the c010/e004 re-review notes
resolution: 'Planning 2026-12-20: promoted to new boss b021, bundled with the phase-guide
  release gate and budget work needed before 0.5.0.'
status: promoted
summary: Release framing in the migration guide and Quickstart is out of date. The
  migration guide's "Boss Edition upgrade and workflow adoption" intro says the package
  declares 0.2.0 and no release number is selected, and the Quickstart says "Boss
  Edition keeps schema 1". Refresh late in the release process (before 0.5.0 ships),
  sooner if it keeps getting flagged.
updated_by: John Hoff
updated_on: '2026-12-20T18:26:32Z'
---

## Observation

**Migration guide.** `packages/crypts-and-commits/src/cac/core/templates/docs/migration-guide.md`, section "Boss Edition upgrade and workflow adoption", opens with:

> Boss Edition is the feature target for these instructions. The development package currently declares 0.2.0, but the Boss Edition release number and tag have not been selected. Do not assume that an installed or published 0.2.0 contains this guide. …

This is out of date:
- The package declares 0.4.0.
- The same guide has a "Boss Edition (0.3.0)" version-specific section.
- The next release is 0.5.0 (ruling c010-e004-next-release-is-0-5-0).

The section's release-agnostic framing ("record the actual source version and the target release…") may still be useful, but the specific version claims are wrong.

**Quickstart.** `docs/QUICKSTART.md`, in the existing-installation upgrade paragraph, says "Boss Edition keeps schema 1 and needs no bulk record conversion". This is the same stale release framing: it names one past release instead of pointing readers at the version-specific migration sections. The c010/e004 independent re-review flagged it.

## Suggested handling

The developer's preference is to refresh this late in the release process, close to cutting 0.5.0, unless reviewers keep flagging it sooner. Both spots were kept out of c010/e004's scope on purpose.
