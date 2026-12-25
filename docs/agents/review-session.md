# Running a review — what the session does

The session's half of the second and fourth rules of [`code-review.md`](code-review.md), moved here
on 2026-12-23. **Read this page** when running a review.
`/pre-pr-review` and `/plugin-pass` are the procedure and hold the commands, and this page is the
rule their steps carry out. What only the plugin pass's session does is on
[`plugin-pass.md`](plugin-pass.md). The case behind a rule is on
[`code-review-evidence.md`](code-review-evidence.md), by its ticket number. **A rule here is
changed here**, as [`changing-review-rules.md`](changing-review-rules.md) says.

## Handing the branch over

**Before the reviewer is started, the session walks the shared absolute-words list** (#864), as the
shared procedure's *Before the reviewer is started* says.

**Every commit on the branch is in a diff a pre-PR reviewer was handed, before the body's
`## Pre-PR review` section is first written** (#781). `tools/review-coverage.py` keeps the subjects
of the commits in each diff handed over, and lists each commit of `origin/main..HEAD` that none
held.

- Each diff is recorded as its own range: a review's, each confirmation's, and each fix sent in a
  message of its own. The range is the whole branch only where the reviewer is handed the whole
  branch, and a commit the brief tells the reviewer it need not read is not recorded.
- A reword that changes a subject records the new one too, so a covered commit stays covered.
- A commit that none held goes to a reviewer first. Before that section is first written, the held
  fixes (#643) are the only ones left out, each marked `yes, not confirmed`. After the last fix
  commit the list is made again, and the fixes that only correct a count (#665) are then the only
  ones.
- The body's `## Pre-PR review` names each diff by the subjects of its commits.

**A probe's raw output is its last report, in `.probe-reports/`** (#589), a file named for the probe
and its arguments, with the command line, the date and the game's version near its top. The reviewer
is handed the report of each probe a figure came from. Where its arguments, date or version are not
the ones the note gives, the probe is run again. The directory is git-ignored, and a run with the
same arguments replaces the file.

**A probe made of a session's own commands and agent spawns gets a records file before its note is
written** (#927). It leaves no report of its own, so the session copies the calls, results and
notices its figures came from out of its transcript, word for word, with
`python tools/session-records.py <transcript> <name>` and a time window or a text;
the script's docstring says how. The file is `.probe-reports/<name>.txt`. The note names it, and
says that it is on one machine and in no commit. The reviewer is handed that file and never the
whole transcript, and a figure from such a probe with no records file behind it is a finding.

**The reviewer's report, and each confirmation, reach the session as a message once the session's
turn has ended** (#648). End the turn to receive one. A question put to the user does not end it
(#654).

## What the reviewer did not check

**The session answers for each thing the reviewer says it did not check** (#636), before the
findings table is written: it checks the item, or sends it back to the reviewer by name. **An item
is checked as the sentence it concerns, and not only as the source the reviewer named**: against
that source, and against what the sentence sits beside in the file. The body says for each item
which was done and what came of it. One that neither can check is written there as left unchecked,
with the reason.

## Fixing

**Every pre-PR finding, and every plugin-pass candidate found real or not verified, is fixed, or
left with its reason written in the pull request's body.** What a fix is checked against before it
is written is in `code-review.md`, under *What the writer checks*.

**A reason in the body does not settle a finding that an item of a closed ticket is unmet** (#928).
`code-review.md`, under *What a reviewer checks*, has the three things that do. A finding whose fix
rewords a claim leaves the item unmet where the ticket asked for the thing the claim described, and
the reviewer that confirms the fix holds it to those three. An item the reviewer lists as not due
yet gets, under the pull request's `## Pre-PR review` and before the body is last edited, a line on
what met it, which the reviewer has confirmed unless it is a gate's pass that the body quotes. One
still unmet then is settled by those three.

**Two kinds of fix are put to Truls before they are written, whichever pass raised the finding**
(#782), and no others:

- one that adds or widens an `error()` reached at load in a mod's shipped Lua, which is anything
  `check_prototypes()`, `on_init` or `on_configuration_changed` runs: it can decide whether a save
  loads;
- one that edits a tracked `CLAUDE.md`: it is what every session is told.

The finding is put to him with the proposed fix, **and beside each claim the proposed wording makes,
the file or the output it was checked against** (#818). Its row reads `no: waits on Truls` until he
answers, and then what he ruled.

**What Truls rules on a finding, a choice between its routes included, is posted on its ticket**
before a commit message or the body relies on it, as the fourth rule of `code-review.md` says (#819,
#892).

**A plugin-pass finding the pre-PR review missed gets its class named**, by the session that fixes
it, in the pull request, **from the pre-PR reviewer's own report** (#820): what the report said it
checked of the passage at fault, quoted, or that it did not mention the passage. Where that report
arrived cut off, step 3 of `/pre-pr-review` prints it whole. A class a script can detect becomes a
section of `scripts/ship-check.ps1`. One that takes judgement becomes a line in `code-review.md`.
"One-off, no rule" is an answer, and is written down like the others.

## Confirming the fixes

**The subagent that raised a finding is continued and confirms its fix** (#592), from the diff of
the fixes with no list of what was done. If it is no longer running, a fresh reviewer confirms them
and the pull request says so. A message costs the reviewer's whole context again for every request
it makes in answering, which is why some fixes wait:

| The fix of | How it is confirmed |
|---|---|
| a finding of the pre-PR review | in the first confirmation |
| a finding raised in confirming those fixes, or in any later answer before the plugin pass's fixes, every one alike | **held** (#643, #653): marked `yes, not confirmed`, and confirmed with the plugin pass's fixes, or by any earlier message whose diff holds it |
| a held finding, where the plugin pass left nothing to fix | in a message of its own, then |
| a plugin-pass finding | by the pre-PR reviewer (#593) |
| a review panel's finding | by the panel member that raised it, in the turn its skill sends, and by the pre-PR reviewer (#892) |
| a finding raised in confirming the plugin pass's or the panel's fixes | in a message of its own, since it has no later one to wait for |
| a defect that an item of the unchecked list turned up, whoever found it | in a message of its own |
| a count alone, from the reading at the foot | not at all (#665) |

**Where a fix is held, the diff of the plugin pass's fixes starts at the parent of that fix's
commit**, and the reviewer is told the finding's number and that its fix is in the diff. The session
then changes the fix's mark in the body to what the reviewer answered.

## Rewording a commit message

**A commit message is reworded when a review corrects what it says** (#640). When a finding corrects
a figure or a claim, the session searches the branch's commit messages for the old one and rewords
each commit that carries it, before the pull request is opened where it can and before the merge
otherwise.

- **History on `main` is left alone.** A branch already pushed is pushed again with
  `git push --force-with-lease`, on an unmerged branch only and never on `main`.
- **The branch is replayed from the reworded commit's own parent, not onto `main`**, which may have
  moved. That commit and every later one get a new hash and no file changes, so the diff of the
  fixes is the same diff.
- **The reviewed commit is held by a local tag, not by its hash**, and the diff of the fixes is
  taken from the tag.

**A message that a later commit on the same unmerged branch corrects is left, when the later message
names the earlier commit by its subject and says what it narrows** (#783). It counts as not
contradicted. The reword stays for a claim nothing later corrects, for a correction whose message
names nothing, and for a finding about a commit message itself.

## The pull request's body

**The body follows the shared
[`pr-body-convention.md`](../../vendor/grado-factorio-tools/docs/pr-body-convention.md)** (#864),
which says how a branch commit is named. The body check runs before the first `gh pr create` and
every `gh pr edit` after it. Below its `Closes #<n>` or `Refs #<n>` lines the body holds, in this
order:

1. **`## Summary`, `## Evidence` and `## Merge Danger`, filled by invoking the
   `mattpocock-skills:pr` skill** before the first `gh pr create` (#738). Where it is not installed
   they are written by hand to its template: a diagram, diff-sketch or tree under Summary,
   **Before:** and **After:** under Evidence, and **Door:** and **Blast Radius:** under Merge
   Danger. The body check fails one missing any of those four markers (#753).
2. **The review sections: `## Pre-PR review`, with every finding** (#610), each with whether it was
   fixed, and one left unfixed with the reason; what met each item of a ticket that was not due yet
   (#928); the entry of each pass cited after the reviewer's last confirmation (#929); and what the
   plugin pass adds.

**It also holds the main session's own cost** (#670), which goes in neither table of
`review-figures.md`: its requests, their tokens summed, the share that is cache reads, and the
context of its first request, as `tools/review-usage.py` prints them. None of its subagents is in
it. A session that did other work before the branch gives the script the text the work began with.
It is read when the body is last edited.

**A body that quotes a `scripts/ship-check.ps1` result is sent only when all of these hold** (#884):

- a run on the head being sent passed, on a tree `git status --porcelain` prints nothing for;
- that head is the pull request's;
- the body quotes that run's pass line word for word.

A run is the head's while the key the gate prints of what it read is the head's (#907). So a reword
that keeps what the gate read leaves the run standing, and a fetch that moves `origin/main` does not
(#903). The gate's section 22 says what the key cannot see. A `scripts/run-gates.ps1` run the body
quotes is made and named the same way.

## The reading after the last fix commit

**What the fixes left behind is read again after the last fix commit** (#663), the plugin pass's
included, and before the body is last edited: a later commit can make older text on the branch false
without touching it. A fix commit after this reading, a review panel's included, means it is made
again.

**First, on a branch that changes a rule, write its line on `code-review-history.md`** (#716), once,
from the rule's final wording. Commit it, run `scripts/ship-check.ps1`, and send the line to the
reviewer in a message of its own, because it restates the rule and is a claim. Wait for the answer;
a finding in it is fixed and confirmed first. The reading is then made on the head after that, of
each of these:

- **Quoted output in the body**: run the command on the head and compare what it prints, but for a
  run the body gives as made on another commit, or with a revert planted on a commit it names.
- **Each count in the body, and each the branch added to tracked prose**: count the rows, cases,
  findings or files it counts.
- **The pre-PR findings cell in the pull request's row of `review-figures.md`**: fill it here and
  not before, from the body's findings table, and again whenever this reading is made again (#715,
  #883). The fill is a commit and moves the head, so the gate run the body quotes for the head is
  made after the last commit of this reading, the fill among them (#933). While the cell is open, or
  says other than that table, no gate run is made for the body but a `scripts/ship-check.ps1` run
  that an edit of it needs to be sent (#884).
- **The branch's own commit messages**: hold each statement of what the change does against the
  code at the head, and reword one that is contradicted, as above.

**The body then says what was read again, and on which commit.** A reading that names no commit
cannot be told from one made before the last fix. **What the reading turns up is fixed like any
finding raised in the last confirmation**: its fix gets a message of its own to the reviewer, what
that fix changed is read again, and the body names the head after it.

**A fix that only corrects a count is the exception, and goes unconfirmed** (#665). It is one whose
every changed line differs from the line it replaces in digits alone, or in a number written as a
word, where the number counts rows, cases, findings, files or commits. Filling the findings cell
counts as one (#883), though it writes words as well. The session commits it, sends no
message, and says in the body's line for the reading that it was not confirmed. A fix that changes
any other word is a new claim and keeps its message.
