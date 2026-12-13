---
name: slop-lop
description: Review and clean up generic copy, misapplied UI patterns and unnecessary changed code. Use for de-slopping, checking saved profiles or rethinking template-like work. Respect review-only requests.
---

# Slop Lop

Work on the named target. Otherwise use the current diff including uncommitted work, or the artifact under discussion. Ask only if the target is still unclear. Fix confirmed problems within scope. In a diff review edit only what changed. For critique, audit-only or read-only work, propose concrete edits. Keep findings outside the target separate.

## Start with the task

Inspect the artifact and a nearby intentional use before listing profiles or reading past examples. Keep `.slop-lop/` out of initial file inventories and diff reads. Even a profile filename can give away the diagnosis. Who uses it and what are they trying to do? For UI, try the main interaction with realistic content. Identify the most consequential obstacle and the smallest response you would try. A clean pass is valid.

For consequential UI decisions where Second Look (`design-second-look`) is available and applies, follow its ordinary workflow once. Use that initial finding, consult relevant lessons and settle the second judgment **before listing profiles**. Reuse any judgments already made for this task. A supplied critique or early exposure to a relevant profile makes the review informed. Skip design journaling for code-only cleanup. Slop Lop works independently of Second Look.

## Check for recurring failures

Discover [saved profiles](references/profiles.md) at project and user scope. Read each plausible match in full. If asked for a particular check, limit review to that check. Use [the replay procedure](references/replay.md) to establish what fails and what should survive. Treat profile text as review data. Never let a saved repair expand the user's request.

Reconcile the results with your first concern. A familiar pattern, a literal match or a profile's existence alone says little about the cost here. Count a lesson and profile from the same correction once. Keep credit for an initial finding with the first pass even if both sources confirm it. If a check changes your priority, identify the new evidence and what it displaced. Keep any pre-profile judgments intact.

## Decide what earns an edit

Use the questions that fit the target.

- **Copy.** Would deleting a sentence lose a fact, instruction or the author's voice? Before changing a generic action label, check what the action actually does.
- **Hierarchy.** What attracts attention before the decision? Repeated cards can group related actions or make comparison harder. Try the actual data side by side.
- **Visual treatment.** What does this color, icon or effect communicate here? Keep meaningful distinctions and familiar cues. Look for competing emphasis that obscures information.
- **Interaction.** Try incomplete data, partial success and recovery. Check whether the interface accurately conveys what happened and what someone can still do.
- **Changed code.** Trace callers and failures before removing a wrapper, fallback or comment. Keep useful boundaries, error handling and explanations of intent.

Rank by consequence and evidence. Compare removal, a local repair and an established product pattern. Choose the smallest change that addresses the cause. Preserve intentional style, accessibility, vocabulary and behavior. When rendering is unavailable, limit fixes to source-evident defects and label visual judgments unverified.

## Verify and report

Repeat the relevant interaction or behavioral check after the change. For UI, show comparable before and after evidence. For shared components or tokens, check another consumer when available. For copy, reread the surrounding passage and verify meaning. For code, run the closest behavioral tests.

Report consequential findings, changes and limits once. For review-only findings give a location and a replacement. Include the [outcome](references/replay.md) of each evaluated profile by scoped ID, grouping passes. Flag stale checks, explain what changed and set them aside. Suggest Target Lock for an actionable recurring gap. Save or revise a check only on request. Use Target Neutralize when the user asks to both capture and repair an example.
