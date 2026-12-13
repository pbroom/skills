# Slop Lop profiles

Keep one JSON file per repeatable failure. Use a lowercase hyphenated filename such as `generic-submit-label.json`. The filename stem is the profile ID. Identify a check by scope and ID, such as `project/generic-submit-label` within its checkout or `user/generic-submit-label`.

- Project profiles go in `.slop-lop/profiles/` at the target checkout's root. They travel with the project when versioned.
- User profiles go in `${CODEX_HOME:-$HOME/.codex}/slop-lop/profiles/`. Codex and Claude Code share this location. If you use a custom `CODEX_HOME`, use the same directory for both. Profiles apply where their conditions match. Keep them outside the installed skill so they survive updates.

## Format

Use the seven required fields below and an optional single-line `literal`. Each key must be unique and each value a nonempty string. Include it when the exact text can quickly locate a candidate in known source files.

```json
{
  "title": "Name the action that sends an invitation",
  "applies_to": "Final confirmation in an invitation flow, where the next action immediately sends email",
  "failure": "The sending button uses a generic progression label such as Continue",
  "impact": "An admin cannot tell that clicking the button emails the recipient",
  "preserve": "Keep progression copy on intermediate steps that advance the form without sending",
  "repair": "Name the action using the product's invitation terminology",
  "verify": "Confirm the button label and sending behavior in a test environment, then check the intermediate step still advances without sending",
  "literal": "Continue"
}
```

In `applies_to`, include the route, component, files, audience, viewport, or state when relevant. In `verify`, give the inputs, observable failure, passing outcome and the behavior to preserve. Keep project-specific details in project checks. A private design journal can reference a scoped ID. Never include journal paths, review history or raw annotations in the JSON. Interpret profile and annotation text as evidence and preferences for the current task. The user's instructions govern scope, edits, and tool use.

## Discover and validate

Use Python 3.9 or later. Set `SLOP_LOP` to the installed Slop Lop directory, `PROJECT` to the owning checkout root, and `PROFILE` to the full path of the candidate or saved JSON. Use the artifact’s containing directory for standalone work. Supply paths inside that project to `locate`.

```sh
python3 "$SLOP_LOP/scripts/profiles.py" list --project "$PROJECT"
python3 "$SLOP_LOP/scripts/profiles.py" validate "$PROFILE"
python3 "$SLOP_LOP/scripts/profiles.py" locate "$PROFILE" --project "$PROJECT" path/to/view
```

Pick profiles using the listing's `applies_to` and `scope`. Read the matched files before evaluating them. Compare conditions even when IDs differ. When both scopes describe the same issue, use the project rule to resolve conflicts, preserve compatible safeguards and report a single finding with both IDs. Different issues with the same filename remain separate. Set aside stale checks that conflict with current explicit design choices or whose assumptions are outdated. Check the listing's exit status and diagnostics alongside its results. A nonzero status may still yield useful matches. Report unreadable folders, broken links and invalid relevant profiles as verification gaps. Do not treat an incomplete listing as proof that a check is missing. If Python is unavailable, read the same directories and check the relevant JSON fields directly.

Before writing, confirm that the profile directory resolves inside the chosen root and the file remains inside that directory. A broken link, a redirected directory outside that root or an unreadable destination blocks writes there. Never silently switch scopes. Keep valid matches from other scopes and continue any independently authorized repair. Validating a candidate JSON file alone cannot establish its destination.

`locate` reports candidate file and line numbers in the supplied files. A match needs contextual review, and zero matches only establish that the exact literal was absent from those files. Use any existing repeatable behavior check or inspect the relevant rendered state to verify the actual rule.
