# Replay a saved check

For a targeted replay, use just the requested profile and occurrence. Reuse existing inspection, judgments and evidence. Do not start a general review or another capture cycle.

1. **Establish the state.** Read the full profile, including `preserve` and `verify`. Confirm the task, scope, preconditions and current behavior. Identify the build or source, inputs and operation. For UI include the viewport and interaction state. Use an isolated fixture when needed and label its limits. A screenshot establishes only visible facts. A text match locates a candidate.
2. **Try to disprove the finding.** Reproduce the failure as described. Check a nearby intentional use or the exception the profile protects. If none is available, say which behavior remains unverified. Respect current explicit choices over stale guidance.
3. **Record the baseline.** Use the scoped ID and one of the outcomes below. If the request is capture-only or review-only, give the proposed repair and stop before artifact edits.
4. **For an authorized repair,** fix the confirmed occurrence in the named editable target. Preserve unrelated work and the intentional use. Rerun the same check on the same inputs and compare the result. If a relevant test is available, show it detecting the original failure and passing after the change. For UI, show the affected states before and after. Repeat the preservation check and check another consumer of a shared change where available.

| Outcome | Evidence |
|---|---|
| Confirmed failure | A matching condition triggers the stated problem. Give the location and effect. |
| Passed within inspected scope | The exercised condition behaves correctly. Name the states covered. |
| Not applicable | A precondition is absent or an intentional exception applies. Explain why. |
| Unverified | The evidence cannot settle the question. Say what is missing. |

Give the initial and final outcomes separately when a repair was attempted. Report any failing subcheck even if others pass. A changed file, successful validation or clean literal search cannot establish a fix. A representative replay can test a profile, but only evidence on the actual target can establish a repair there.

If Second Look is in use, put the scoped profile ID and the result beside the same source in its private case when one is warranted. Reuse that evidence. Keep private notes and lesson identifiers out of shared profiles and reviewer payloads.
