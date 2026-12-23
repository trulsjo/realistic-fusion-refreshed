# Changing a review rule

Moved out of the head and the foot of [`code-review.md`](code-review.md) on 2026-12-23. **Read this
page** before changing a rule on `code-review.md`, [`review-session.md`](review-session.md) or
[`plugin-pass.md`](plugin-pass.md), and when a line of a wrapped file will not wrap.

## Where each part goes

**A rule is changed on the page that words it first, and then in the skill step that carries it
out** (#630). `CLAUDE.md` and the intros of the two skills, `.claude/skills/pre-pr-review/SKILL.md`
and `.claude/skills/plugin-pass/SKILL.md`, name the section to read and when, and state no rule.

| What | Where | When |
|---|---|---|
| the rule, and a sentence of why | the page that words it | the commit that changes it |
| its measurements and its case | [`code-review-evidence.md`](code-review-evidence.md) | the same commit |
| its date, its ticket and who decided it | [`code-review-history.md`](code-review-history.md) | the reading after the last fix commit, from the final wording (#716) |

**Every sentence of the rule's section, and each skill step that carries it out, is read against the
new wording** (#610, #788).

**The changed rule is applied to the case that prompted it before its first commit** (#714): across
the tracked files, by the rule's own search where it gives one, each hit read against the new
wording. The pull request's body lists what it found.

## Why these are rules and not changes to the plugin

`code-review:code-review` is installed in Claude Code's plugin cache on each machine, and the next
plugin update would undo an edit there. So the rules are written here, and `/plugin-pass` runs the
pass from this repository's own skill, with the plugin's five tasks in the plugin's words (#626).
**A change to the plugin reaches this repository only when someone edits that skill.** The plugin
tells none of its reviewers to modify the tree, so the rule on planting binds whatever runs beside
it (#610).

## The wrap width

`code-review.md` names the wrapped files, and section 12 of `scripts/ship-check.ps1` holds both the
width and that sentence. Its failures name the file, the line and the command that mends it, and its
section comment has what it leaves alone. What a failure does not say:

- **A figure grouped in thousands stays on one line** (#662), and both rewrap tools keep one
  together. One already split in a file outside the wrapped ones is mended by hand:
  `tools/rewrap.py` refuses that file (#717), and `markdown-rewrap.ps1` in the tools submodule,
  which takes any Markdown file, rewraps only from a line over the `-MaxLineLength` it is given.
- **`tools/rewrap.py` can break inside a code span, and `markdown-rewrap.ps1` does not** (#908), but
  where a line it rewraps from starts inside a span opened on the line before. With the file alone,
  `python tools/rewrap.py <file>` lists its long lines and writes nothing.
- **`markdown-rewrap.ps1 -Comment` rewraps a script's comments.**
- **A line is counted in UTF-16 code units**, where `awk` in Git Bash counts bytes.
