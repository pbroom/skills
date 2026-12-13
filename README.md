# skills

Agent skills for [Claude Code](https://claude.com/claude-code) and [Codex](https://developers.openai.com/codex/skills).

| Skill | What it does |
|---|---|
| [orchestration-mode](orchestration-mode/SKILL.md) | Hands implementation work to background subagents so the main session stays free for discussion and new requests. It turns on only when you ask for orchestration, coordinator or dispatcher mode. |
| [resolve-issues](resolve-issues/SKILL.md) | Works through a repository's open GitHub issues and PR feedback, including inline review threads, PR and issue comments, and reviews that aren't stale. It ranks the work, then checks and resolves each item in turn. |
| [slop-lop](slop-lop/SKILL.md) | Finds and fixes generic copy, design choices that get in the way, and unnecessary code. Keeps familiar patterns that serve the task. |
| [target-lock](target-lock/SKILL.md) | Saves or updates a recurring check and replays the example. Capture leaves the artifact alone by default. |
| [target-neutralize](target-neutralize/SKILL.md) | Runs Target Lock, fixes the confirmed occurrence and verifies the repair and the intentional use. |

## Install

Clone the repo and link the skills you want into your personal skills folder.

```bash
git clone https://github.com/pbroom/skills.git ~/pbroom-skills
```

```bash
ln -s ~/pbroom-skills/orchestration-mode ~/pbroom-skills/resolve-issues ~/.claude/skills/
```

For a single project, place the skills and their dependencies together in that project’s `.claude/skills/`.

## Teach slop-lop a check

Slop Lop works on its own. Add Target Lock for capture and Target Neutralize for capture with repair. Install the three as siblings to use the full workflow.

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
ln -s ~/pbroom-skills/slop-lop ~/pbroom-skills/target-lock ~/pbroom-skills/target-neutralize "${CODEX_HOME:-$HOME/.codex}/skills/"
```

```bash
mkdir -p ~/.claude/skills
ln -s ~/pbroom-skills/slop-lop ~/pbroom-skills/target-lock ~/pbroom-skills/target-neutralize ~/.claude/skills/
```

Attach an example and describe what got in the way. Use `$` in Codex and `/` in Claude Code.

| Request | Example in Codex |
|---|---|
| Review and clean up a target | `$slop-lop Review this diff and fix confirmed issues.` |
| Save a check without changing the example | `$target-lock Remember this misleading confirmation label for this project.` |
| Save a check and fix the example | `$target-neutralize Capture this label problem and fix the confirmation screen.` |

Both capture workflows reuse matching [profiles](slop-lop/references/profiles.md) and request [cross-provider review](target-lock/references/reviewer.md) for new or revised checks where authorized. The check belongs to the project by default. Ask explicitly for a user-wide check. Its scope never expands the target of a repair.

For design reviews, start with the actual task. If you also use Second Look (`design-second-look`), finish its two judgments before opening saved profiles. A profile can then add evidence to the decision without changing the record of the earlier judgments. The three skills here have no dependency on a private design journal.

## License

[MIT](LICENSE)
