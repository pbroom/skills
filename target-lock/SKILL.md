---
name: target-lock
description: Save an annotated example or recurring mistake as a reusable Slop Lop check and replay it. Use on explicit requests to remember or refine a check. Capture alone leaves the artifact unchanged.
---

# Target Lock

Capture one recurring failure from the user's example. By default, change only the profile. For review-only requests, inspect and propose the check locally without writing a profile, requesting a reviewer or editing the artifact. When called by Target Neutralize, return the profile and initial replay to that skill. It owns the repair and final report. When invoked directly, repair the example only if the user requests it too.

## Understand the example

Identify the element or passage, the task it interrupts and the condition that makes it a problem. Inspect the source or reproduce the state when accessible. Separate visible facts from inferred behavior or cause. Use the user's interpretation. Ask a focused question only if unresolved interpretations would lead to different checks.

For a consequential design choice, use the ordinary Second Look (`design-second-look`) workflow if available. Complete both judgments before listing profiles. A supplied diagnosis or annotation is informed. Reuse any prior assessment. A capture request alone needs no independent design exercise or weekly sample.

## Capture or reuse the check

1. Resolve the owning checkout from the target. Default to project scope. Use user scope when requested. If ownership remains unclear, ask where to save it. [List existing profiles](../slop-lop/references/profiles.md) at both scopes before writing. Check directory diagnostics before any write, including staging a candidate.
2. Compare the failure and conditions, including exceptions. Reuse an equivalent profile at the intended scope unchanged. Refine an incomplete match under its existing ID, retaining valid exceptions and verification steps. Keep distinct failures separate. Resolve conflicts before choosing a filename. Never overwrite an unreadable or unrelated check.
3. For a new or revised profile, generalize only as far as the evidence supports. Describe the observable failure, its consequence and an intentional use to keep. Try another plausible occurrence and a lookalike that should pass. Use exact text and selectors as optional locators. Keep private links, screenshots, customer data and journal details out of the profile.
4. Get [cross-provider review](references/reviewer.md) for every new or revised draft, including capture-only requests. If uncertain about the generalization, include that question. Apply useful feedback and follow the reviewer's revision rules. When review is unavailable, continue locally and report review pending with the concrete blocker.
5. Validate the candidate under its intended filename before replacing a valid file. Check for concurrent edits. Save it, validate the saved JSON and confirm normal discovery returns the right scope, ID and path. For an unchanged profile verify that same identity without rewriting or requesting another review. Never claim it was saved if validation or discovery failed.

## Replay and hand off

[Replay only this check](../slop-lop/references/replay.md) on the original example or a clearly labeled representative occurrence. Preserve the baseline, including any intentional use. For a directly requested repair, use the repair steps in the same replay procedure without another capture or confirmation. A blocked profile step need not stall an authorized repair confirmed directly on the artifact. With no repair request, leave the artifact alone and propose a specific change for any confirmed failure.

Link the profile and report its scope, whether it was created, revised or reused, reviewer model and material feedback or pending status, and what triggered the check. Distinguish profile readiness from replay and repair outcomes. Missing evidence leaves replay pending. For Target Neutralize, hand these facts back for its combined report.
