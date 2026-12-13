---
name: target-neutralize
description: Save or refine a Slop Lop check, then fix the targeted occurrence and verify the repair. Use when the user asks to both remember and fix a failure, or invokes Target Neutralize on an example.
---

# Target Neutralize

Invoking this skill requests both capture and repair of the specified issue. Continue through verification without asking for the same permission again. A user-wide check never authorizes a wider sweep.

Honor narrower instructions first. For a review-only request, inspect and propose the check and repair locally, then stop before profile writes, reviewer requests or artifact edits. For capture-only requests or an artifact you cannot edit, complete the authorized capture and replay, then report the proposed repair. Respect any explicit limit on writes, including journal writes.

## Capture once

Follow [Target Lock](../target-lock/SKILL.md) through its initial replay. Use the same target, interpretation, existing profile search, cross-provider review for new or revised checks, validation and discovery. Reuse a valid matching profile and any baseline already established for this task.

## Repair the example

1. Use [Slop Lop's targeted replay](../slop-lop/references/replay.md) to confirm the current failure on the actual editable target before changing it. Reuse the initial replay where it already establishes this. A representative example alone cannot justify changing a different artifact.
2. Fix the confirmed cause now. Keep the change local to the requested occurrence and necessary supporting code. Preserve the legitimate lookalike. If the original already passes, the check is stale or the evidence is insufficient, leave the artifact intact and explain the finding. If editing is blocked, give the exact remaining repair and blocker.
3. Repeat the failing check and the preservation check under comparable conditions. Use the project's existing tests when practical. For visual changes provide before and after evidence. If the issue persists, continue the authorized repair and retest. Distinguish a change awaiting verification from a verified fix.

Treat capture and repair as separate outcomes. A blocked reviewer, profile write or validation does not prevent an independently supported repair in scope. Use the original evidence if the profile is unavailable. A blocked repair does not invalidate a saved check. Never weaken the check to make the result pass.

Finish with a single report covering the linked profile and its review status, what failed before, what changed where, what passed afterward and any uncertainty. Include the reviewer model and material feedback when reviewed. Avoid duplicate journal entries or an unrelated cleanup pass.
