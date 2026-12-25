# Code review — this repository's values and four rules

**The procedure is
[`code-review-procedure.md`](../../vendor/grado-factorio-tools/docs/code-review-procedure.md),
and the shared rules
[`code-review-rules.md`](../../vendor/grado-factorio-tools/docs/code-review-rules.md)**, both in
the tools submodule at its pin (#864). Read both with this page, which gives this repository's value
for each of the procedure's parameters and then its own four rules, one section each. Other pages
call them the first to the fourth, in the order they stand here. Where the submodule is not
initialised the shared pages are on GitHub, the
[procedure](https://github.com/trulsjo/grado-factorio-tools/blob/main/docs/code-review-procedure.md)
and the
[rules](https://github.com/trulsjo/grado-factorio-tools/blob/main/docs/code-review-rules.md),
whose `main` may be ahead of the pin. A rule the shared pages hold is named here only where this
repository's own leans on it, and the shared page's wording is the rule.

**Every branch gets two passes.** **The pre-PR review** is one fresh reviewer before the pull
request exists, run by `/pre-pr-review`. **The plugin pass** is this repository's run of the
`code-review:code-review` plugin on the open pull request, run by `/plugin-pass`. It departs from
the plugin in two things (#626): the session does the plugin's three opening steps itself, and one
verifier takes the place of its scorers. `mattpocock-skills:code-review` and the built-in
`code-review` are neither pass; write the qualified name where it matters which.

**This page is what a reviewer needs, and what anyone who writes a fix, a commit body or a ticket
needs.** The rest is read when its condition holds:

- **Running a review, from handing over the diff to the last edit of the pull request's body**:
  [`review-session.md`](review-session.md), the session's half of the second and fourth rules.
- **Running the plugin pass, adding a pull request's rows to
  [`review-figures.md`](review-figures.md), or revisiting the fourth rule**:
  [`plugin-pass.md`](plugin-pass.md).
- **Changing a rule on any of these pages, or rewrapping a file the next paragraph names**:
  [`changing-review-rules.md`](changing-review-rules.md), before the first edit.
- **Doubting a rule, or wanting the case behind it**:
  [`code-review-evidence.md`](code-review-evidence.md), by the rule's ticket number. Who decided a
  rule and when is on [`code-review-history.md`](code-review-history.md).

**This file, `docs/agents/review-figures.md`, `docs/agents/code-review-history.md`,
`docs/agents/code-review-evidence.md`, `docs/agents/plugin-pass.md`,
`.claude/skills/pre-pr-review/SKILL.md`, `CLAUDE.md` and `scripts/CLAUDE.md` are wrapped at 100
characters**, which section 12 of `scripts/ship-check.ps1` holds. The `pre-commit` hook holds the
comment lines of a script, a hook or a workflow and the `#` lines of a tool to the same width (#863,
#902). **Nothing else has a width: a long line there is not a finding, nor is one the hook holds**
(#667).

## This repository's values

The procedure's parameters, each as it holds here (#864):

- **When: both.** The pre-PR review before the pull request, and the plugin pass on it.
- **Second pass: every PR**, run by `/plugin-pass` (`.claude/skills/plugin-pass/SKILL.md`).
- **Trigger page:** this page, which the *Code review* section of `CLAUDE.md` says to read and
  when.
- **Brief template:** `.claude/skills/pre-pr-review/SKILL.md` for the pre-PR review and its
  confirmation; `.claude/skills/plugin-pass/SKILL.md` for the five reviewers and the verifier.
- **Reviewer's copy:** a worktree of its own, made first, as the third rule says.
- **Further reading:**
  [`claim-grades.md`](../../vendor/grado-factorio-tools/docs/claim-grades.md) for a claim in
  `docs/adr/` or `docs/research/`. Of the pages listed above a reviewer reads the paragraph of
  `plugin-pass.md` the third rule names, where it plants, and the ones the diff changes or whose
  rule a changed skill step carries out.
- **Check run:** the session's local runs, `scripts/run-gates.ps1` on a branch that combines
  tickets, or `scripts/ship-check.ps1` alone on a markdown-only one, as the *State* section of
  `CLAUDE.md` says, with the output of each command a ticket's acceptance criteria name. The
  reviewer is handed their output.
- **Raw output:** a probe's last report in `.probe-reports/`; the records file there of a probe run
  in a session, a missing one being a finding (#927); a rig's report in `.rig-reports/`.
- **Test claims:** a gate's `-SelfTest`, by its halves' names; a planted change, as the third rule
  says.
- **Where recorded:** the pull request's body, under `## Pre-PR review`, for the pre-PR review;
  two comments on the pull request and its rows in `review-figures.md` for the plugin pass.
- **Merge workflow:** `.github/workflows/gates.yml`, which is advisory: `main` has no branch
  protection.
- **Threshold: the verdict *real*, and *not verified* with it**, for the plugin pass. The pre-PR
  review's threshold is every finding.
- **Lanes:** the plugin pass's five reviewers; the pre-PR review has one.
- **The grade:** the plugin pass's verifier's verdict. The pre-PR reviewer gives none.
- **Who fixes the rest:** the session, each finding at the threshold that is not left with its
  reason, which for an unmet item of a closed ticket can only be a comment of Truls's on the ticket
  that allows it (#928), but the two kinds of fix [put to Truls first](review-session.md#fixing)
  (#782).
- **Commit-message rewrites: yes** (#640), and a later message that names and narrows an earlier
  one is left (#783).
- **Cost records:** the two tables of `review-figures.md`, and the main session's own cost in the
  pull request's body (#670).
- **After-merge steps:** none. Where the review panel of [`review-panel.md`](review-panel.md)
  reviewed the pull request, its skill switches the IDs.

## The verdict sorts the comment, not the report

**Report every candidate a reviewer raised, whatever the verifier found of it.** The shared page's
*The threshold sorts the comment, not the report* holds here, with the verdict as the grade (#128,
#626). The plugin pass's verifier finds each candidate real, not real, or not verified, and the
verdict decides which of two comments on the pull request lists it, and nothing else:

- the `### Code review` comment has each candidate found **real or not verified**, and says which;
- a second comment has each one found **not real**, with the verifier's reason, and what a reviewer
  mentioned without raising.

Where the session reads the source differently from the verifier, it says so beside the verdict, in
the comment the verdict put the candidate in, and a human decides.

**The pre-PR reviewer gives its findings no score**, and every one is reported (#610).

## Review the prose, not only the code

**Every gate here checks machinery, and none reads English.** Whether the sentence beside a number
says what the number says is a review job, and it is where this repository's mistakes live:
[three of five defects across two rounds were claims rather than
code](code-review-evidence.md#measured-not-assumed-230-328-and-329).

### What a reviewer checks

**The shared page's *Prose* checks, in its wording** (#864), and these beside them:

- **A superseded figure is grepped for across the repository, and every hit in a file that records
  a measurement is read** (#331). Start in `docs/adr/` and `docs/research/`, but the test is the
  kind of file and not the directory: `CLAUDE.md` records measurements, and so do the review pages.
  The survivor sits in a file the diff never opened. An old figure still presented as current is the
  defect; one inside a superseded block, whose note carries a date or an issue number, is not. A
  claim in the change's own body to have corrected a section is itself reviewable. An author who
  greps first saves a round, and the obligation is still the reviewer's.
- **When a change alters a rule, every sentence of that rule's section is read against the new
  wording** (#610). A sentence beside the amended rule can still read the old way with no figure in
  it to search for.
- **A claim the diff narrows, retracts or deletes the subject of is searched for by its meaning**
  (#696): by the claim's subject and its synonyms, not the diff's old wording, across the tracked
  files, each hit read. Other statements sit in the glossary, a generated report, a note, a skill,
  a script's help, comments and printed labels, a sentence that names a script the diff deletes, and
  a heading with each link that quotes it. **The search is done when the report lists each claim,
  the files searched for it, and each hit, as a finding or as checked, each checked hit quoting the
  words it was checked on** (#752).
- **A change is held against what each ticket it closes asks for, not only its acceptance criteria**
  (#928). That is four things: the ticket's goal, its acceptance criteria, Truls's rulings on it,
  and each item under its triage brief's *Desired behavior*. The body's *Proposal* counts only where
  the ticket has no triage brief, since the brief replaces it. Where two of them disagree, Truls's
  latest ruling holds, then the latest triage brief, then the body, and the list names what was
  replaced. A ticket that states no goal is listed as stating none. **An item the change leaves
  unmet is a finding, though the pull request says that it is unmet.** An item that cannot apply
  once a false statement in the ticket is corrected is listed as that and not as unmet, where the
  pull request says so (#701). One of three things settles an unmet item: the work is done; the pull
  request says `Refs #N` in place of `Closes #N`; or a comment of Truls's on the ticket allows it.
  Disclosing the item settles nothing, and neither does rewording a claim to match what was built.
  An item that can be met only later, once the pull request is open or after the last fix commit as
  the history line below, but before the body is last edited, is listed as not due yet, with when it
  is due. The pre-PR reviewer confirms what met it, but for a gate's pass, which the body quotes.
  One still unmet at that edit is an unmet item, and one due only after it is unmet from the start.
  The pre-PR reviewer checks this.
- **Each check or self-test half the change adds, and each passing run its body or a commit message
  cites as evidence, has a failing run behind it** (#929), since one that passes with its code
  broken or the change taken out shows nothing. For an added check the entry names each thing the
  check is said to hold, and for each the run in which the check, unchanged, fails on it with that
  one thing broken or taken out. A thing with no such run is a finding. For a cited pass it is the
  run that fails, on what the pass is cited for, with the change reverted. Where a pass has none,
  one cited for prose or help text, or for configuration where no revert of the change applies, may
  instead have what the check reads of the change and what in it the check would have refused. Any
  other pass has what the check reads and why it could not have failed on this change: it is then no
  evidence for the change, and citing it as such is a finding by the shared page's rule on a cited
  check. A cited pass with none of these is a finding. A run of many gates quoted in one line has an
  entry for each gate that reads the change, and one for the others together, which read none of it
  and are no evidence for it. The reviewer that confirms a fix makes the entry of each check the fix
  adds and of each pass cited since its lists, and a pass cited after its last confirmation gets its
  entry in the body, from the session. The evidence is the author's, and the pre-PR reviewer checks
  it: it plants a revert of its own, as the third rule says, only where that evidence holds no
  failing run.

**The fixed state is reviewed, not just the original** (#592). A confirmation by the reviewer that
raised a finding is weaker than fresh eyes; the plugin pass is the full second round.

### What the writer and the reviewer both check

- **A change to a figure in a note changes its row in that note's `## Current figures` table in the
  same commit**, and a superseded figure loses its row (#602). The table holds the headline figures
  the note stands behind, not every one. Section 10 of `scripts/ship-check.ps1` fails a row with no
  link in its Section cell, or a figure written nowhere below the table, and section 11 one whose
  link names no heading. Whether the row is the figure the note *currently* stands behind is read
  for (#616).
- **A figure the diff writes for a named quantity is read against every other statement of that
  quantity in the tracked files** (#593). Either the values agree, or each statement says what it
  measures and names the others as different measures.
- **A claim in `docs/adr/` or `docs/research/` is graded** *Measured*, *Read from source* or
  *Inferred*, as
  [`claim-grades.md`](../../vendor/grado-factorio-tools/docs/claim-grades.md) defines them (#720).
  That covers new prose there and the whole of any paragraph a change edits, and nothing
  retroactively. No gate checks it.
- **A claim about another mod is read from its portal entry before it is judged or rewritten**
  (#780): `https://mods.factorio.com/api/mods/<name>/full` has its declared `factorio_version`,
  dependencies and releases, which no file in the tree stands in for. A reviewer or a verifier names
  the release it read.
- **On a branch whose diff changes the `vendor/grado-factorio-tools` gitlink, a claim about what a
  tool can or cannot do is held against the submodule at the new pin** as well as against `tools/`
  and `scripts/` (#871), whichever repository's tool it is about. What moved is
  `git -C vendor/grado-factorio-tools diff --stat <old> <new>`, the two commits being the gitlink's
  before and after.
- **A sentence saying a case cannot be tested, made or reached, or needs a stub or a mock, names
  what was tried and how it failed** (#914). It holds in tracked prose, a commit message, a pull
  request's body, a ticket and a reply to a reviewer, and a reviewer raises one that names nothing
  tried. The claim is tested before it is made: the next reader takes "cannot" as the end of the
  search.

### What the writer checks

- **A fix a review asked for that adds or widens an `error()` reached at load in a mod's shipped
  Lua, or edits a tracked `CLAUDE.md`, is put to Truls before it is written** (#782), as
  [`review-session.md`](review-session.md#fixing) says.
- **A fix is checked against its source before it is written, whoever supplied its words** (#632).
  An enumeration or a figure taken from a reviewer, a finding or an earlier reply is checked like
  one the author worked out. A fix written after a review is the least-checked text on a branch.
- **A ticket is such a source too** (#701). A claim it makes about an earlier pull request, issue or
  commit is read from that source before the session implementing it restates it in tracked prose or
  a commit body. Where they disagree the source wins, and the pull request says where the change
  departs from the ticket. That is for a false statement in a ticket, and for an item that cannot
  apply once such a statement is corrected, as work on a sentence that is not there. Any other work
  the ticket asks for and the change leaves undone, as where the ticket names the wrong file, is an
  unmet item, which *What a reviewer checks* says how to settle (#928).
- **A ticket's evidence and a retrospective's are read from their source the same way** (#637): a
  figure, or a claim about a past pull request, issue or commit, before the ticket is published or
  the retrospective's candidate is put forward. A ticket's evidence also follows the four rules of
  `claim-grades.md`'s *Tickets and ruling comments* (#657, #864).
- **A fix that changes what a rule allows has the rule's section read again before it is sent**
  (#788): every sentence of it, and each skill step that carries the rule out, against the new
  wording.
- **After the last fix commit, what the fixes left behind is read again** (#663): the counts, the
  quoted output and the branch's own commit messages.
  [`review-session.md`](review-session.md#the-reading-after-the-last-fix-commit) has what is read,
  and which fix from that reading goes unconfirmed.

## A review that plants takes its own worktree

**Any review pass that modifies the working tree to test something does it in a worktree of its
own** (#311), made first as [`plugin-pass.md`](plugin-pass.md)'s paragraph that opens "The plugin
pass's subagents work in a worktree that is not the session's" makes the pass's, and removed
afterwards (#816). Its directory, and its throwaway branch where it has one, are named for the
plant, not the pass. Where that paragraph would leave the pass in the session's checkout, nothing is
planted. In a shared checkout every other agent's gate run sees the planted line.

**`git checkout -- <file>` on a shared checkout is unsafe while other agents are running**: it
removes every agent's uncommitted edit to the file, not only yours. In your own worktree it is safe.

**Scratch files go in a directory that is yours alone**: inside your worktree, `mktemp -d`, or the
session's scratchpad. A fixed path such as `/tmp/probe.lua` is one a parallel agent may pick too.

**A planted proof for the workflow runs on a throwaway branch, through its manual trigger** (#813).
To show a step of `.github/workflows/gates.yml` going red, push the planted commit to a branch made
for it from the head under review, start `gh workflow run gates.yml --ref <that branch>`, and delete
the branch once the run is recorded. Never on a branch that merges: a rebase merge puts the plant on
`main`, where a `git bisect` can stop.

**A gate that fails once and then passes on every re-run, with nothing changed in between, is
another agent's plant, not a flaky gate.** Check `git status` and `git worktree list` before
investigating it.

## A review before the pull request, and the plugin pass after it

**Every branch gets a pre-PR review before its pull request exists** (#592), or one for each part of
it that is reviewed apart (#781). One fresh subagent runs each, and the review is defined by what
that subagent is handed, whatever started it:

- the diff against `origin/main`, fetched first and never the local `main` (#755, #758), or the diff
  of the part of the branch it reviews (#781); the commit messages of that range; and a draft of the
  pull request's body, its `Closes` or `Refs` lines and the template's three headings (#864);
- this file, and the shared `code-review-rules.md`;
- on a branch that records measurements, the probes' raw output; on any other, the result of the
  gates that were run.

**When an implement skill says to close out with `/code-review`**, it means this review, and no pull
request is needed for it.

**Every pull request gets the plugin pass after it is opened** (#593), a documentation-only one
included.

**The reviewer reads whole each agent-facing file the diff changes** (#647): a skill file, a page
under `docs/agents/`, a `CLAUDE.md`. Its brief names them. A sentence a change made false and did
not touch is in no hunk. **Where the diff changes a step of a skill, the step is held against the
rule it carries out**, on this page, `review-session.md` or `plugin-pass.md`: it restates none of
the rule's reasons and leaves out nothing the rule requires.

**A figure from a probe is checked against the probe's report, and the reviewer does not start the
game for it** (#589). A report whose arguments, date or game version are not the ones the note gives
is not that figure's evidence. **A probe run in a session, by its own commands or agent spawns, has
a records file in place of a report** (#927), which the note names, and a figure from one with no
such file behind it is a finding.

**A commit body takes its reason from the ticket, and leaves what the change says to the diff**
(#671), on every commit from the first. It says why the change was made, cites the ticket, and names
the file or the symbol the commit changes. It neither quotes nor paraphrases a sentence the diff
adds: a review that corrects the sentence would make the body false.

**A decision Truls gives in a session, an approval of a wording included, is posted on its ticket
before a commit message or the pull request's body relies on it** (#819). The comment names what he
decided and where, not his words, as [`issue-tracker.md`](issue-tracker.md) says a decision comment
does. The reviewer holds a claim that he approved or decided something against the ticket's
comments, and one with no comment behind it is a finding.

**A branch that changes a rule adds its line to `code-review-history.md` after the last fix commit**
(#716), so its absence before then is not a finding.

**The reviewer ends its report with what it did not check** (#636), and the session answers for each
item.

**The reviewer that raised a finding confirms its fix** (#592), from the diff of the fixes, by
reading each against its own finding. For an unmet item of a ticket it also reads what the diff does
not hold (#928): the output made since the review that shows the work done, the pull request's
`Closes` and `Refs` lines, and Truls's comments on the ticket. **A fix that adds a sentence adds a
claim, and the confirmation checks it like any other.** The pre-PR reviewer confirms the plugin
pass's fixes too (#593), and a review panel's beside the panel member that raised the finding
(#892).

**What only the session running the review acts on is on [`review-session.md`](review-session.md)**:
which commits a reviewer was handed, which fixes are held or put to Truls first, what the pull
request's body records and when it may be sent, when a message is reworded, and the reading after
the last fix commit.
