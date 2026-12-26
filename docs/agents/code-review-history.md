# Code review rules — who decided each, and each amendment since

The dated record behind [`code-review.md`](code-review.md): who decided each of its four rules, and
when and by which ticket each was amended. It was part of that file until 2026-10-10 (#672). Each
passage below is as it stood there, so "this file" and "here" in one mean `code-review.md`. The move
changed four links in the first passage, which pointed at headings of that file, and no other word.

**Read this page** when a rule is being changed, and when the date or the origin of a sentence in
`code-review.md` is in question. Reviewing a branch does not need it. **The rule is the one
`code-review.md`, `review-session.md`, `plugin-pass.md` or `changing-review-rules.md` words.** A
passage here says what a rule was when the passage was written, and that page says what it is. **An
amendment is added here**, as a dated line under *Amendments since 2026-10-10* at the foot, at the
reading after the last fix commit on the branch that changes the rule, from its final wording
(#716).

## The four rules, and what changed each

The head of `code-review.md` until 2026-10-10. The list that then stood there named the four and
said in a line what each is about, until 2026-12-23; the headings of that file name them now.

1. **[The threshold gates the comment, not the
   report](code-review.md#the-verdict-sorts-the-comment-not-the-report)** — decided by Truls,
   2026-08-26, settling [#128](https://github.com/trulsjo/realistic-fusion-refreshed/issues/128);
   amended 2026-10-05 (#592).
2. **[Review the prose, not only the code](code-review.md#review-the-prose-not-only-the-code)** —
   decided by Truls, 2026-09-03, after
   [#230](https://github.com/trulsjo/realistic-fusion-refreshed/pull/230); its third rule widened
   from the file to the repository on 2026-09-14, settling
   [#331](https://github.com/trulsjo/realistic-fusion-refreshed/issues/331); its last rule narrowed
   2026-10-05 (#592), and what it says of the plugin pass changed 2026-10-07 (#593); a rule for the
   notes' figure tables added 2026-10-06 (#602); a rule for the session that writes a fix added
   2026-10-07 (#632), and widened on 2026-10-08 (#637) to a ticket's evidence and a retrospective's;
   a rule for the older text a fix leaves behind added 2026-10-09 (#663), and narrowed the same day
   for a fix that only corrects a count (#665).
3. **[A review that plants takes its own
   worktree](code-review.md#a-review-that-plants-takes-its-own-worktree)** —
   [#311](https://github.com/trulsjo/realistic-fusion-refreshed/issues/311), after the review of
   [#309](https://github.com/trulsjo/realistic-fusion-refreshed/pull/309) on 2026-09-10.
4. **[A review before the pull request, and the plugin pass after
   it](code-review.md#a-review-before-the-pull-request-and-the-plugin-pass-after-it)** — decided by
   Truls, 2026-10-05, settling
   [#592](https://github.com/trulsjo/realistic-fusion-refreshed/issues/592), under the name "One
   review before the pull request". It also changed wording in the first two, dated where it sits,
   and wrote the plugin's name out in full throughout. Since 2026-10-07 (#624) the table under it
   has a row for each branch and not for each pass on #579, and two rules beside it say who adds a
   row and when the rule is revisited. Its rule on when the plugin pass runs was reversed by Truls
   on 2026-10-07, in his verdict on
   [#593](https://github.com/trulsjo/realistic-fusion-refreshed/issues/593), written here by #627:
   the pass runs on every pull request. The section's name changed with that, and the table gained a
   column for the findings that were serious. Since 2026-10-07 (#631) the table also has a column
   for what the pre-PR review cost, and the section says what a token figure in it measures. Since
   2026-10-08 a second table gives what each pass used over all its requests (#634), and the section
   has two more rules for the session: what it does with the list of things the reviewer did not
   check (#636), and that a commit message is reworded when a review corrects what it says (#640).
   Three more from the same day: the reviewer reads whole each agent-facing file the diff changes
   (#647), a finding under 75 raised while the fixes are confirmed has its fix confirmed with the
   plugin pass's fixes (#643), and the session ends its turn to receive what the reviewer sends
   (#648). The evidence under that last one was corrected the same day (#654), which added that a
   question put to the user does not end the turn. Since 2026-10-09 (#644) the two tables are on a
   page of their own, [`review-figures.md`](review-figures.md), and what was said of one pull
   request in the sentences around them is a cell of its row. The row rule changed with that: the
   two added lines are the whole edit, and a pull request's figures go nowhere in this file. The
   same day (#661) one tracked script, `tools/review-usage.py`, took the place of the script in the
   skill's step and of the one #656's session wrote for the plugin pass's cells, and the section
   says which word the session puts in each subagent's description so that the script can sort it.

## Where a rule is changed

The paragraph of `code-review.md` under its list, until 2026-10-10. A shorter one stood there until
2026-12-23 and is now on [`changing-review-rules.md`](changing-review-rules.md), and what the steps
of the skill carried out up to #665 is listed here. A later one is a line at the foot.

**A rule is changed in this file** (2026-10-07, #630). `CLAUDE.md` and the intro of
`.claude/skills/pre-pr-review/SKILL.md` each stated parts of the four until then, so a rule that
changed had three files to change in: #627 edited all three to write one verdict. Both now name the
section to read and when to read it, and state no rule. The skill's steps are the pre-PR review's
procedure, and they still say what they carry out: what the reviewer is handed, that it confirms the
fixes of its own findings and reads a fix's added sentence as a new claim, that every finding goes
in the pull request's body, and that a planted change takes a worktree. Since 2026-10-08 they carry
out two more: the session answers for what the reviewer did not check (#636), and rewords a commit
message a review corrected (#640). Two of the earlier ones changed the same day: what the reviewer
is handed now names the files it reads whole (#647), and which of its confirmations answers for a
fix depends on the finding's score (#643). They carry out one more from that day: the session ends
its turn to receive what the reviewer sends (#648), which a question put to the user does not end
(#654). Since 2026-10-09 the step that spawns the reviewer gives it the description the usage
script sorts it by (#661), and they carry out one more: after the last fix commit the session reads
again what the branch and the body count and quote (#663), and sends no message for a fix from
that reading that only corrects a count (#665). A change to one of those is made here
first and then in the steps.

## The threshold gates the comment, not the report

The opening of that section until 2026-10-10.

Decided by Truls, 2026-08-26, settling
[#128](https://github.com/trulsjo/realistic-fusion-refreshed/issues/128). Where the findings under
the threshold are posted was changed on 2026-10-05, settling
[#592](https://github.com/trulsjo/realistic-fusion-refreshed/issues/592).

## Review the prose, not only the code

The opening of that section until 2026-10-10.

Decided by Truls, 2026-09-03, after
[#230](https://github.com/trulsjo/realistic-fusion-refreshed/pull/230). Its third rule widened from
the file to the repository on 2026-09-14, settling
[#331](https://github.com/trulsjo/realistic-fusion-refreshed/issues/331). Its last rule, on the
fixed state, was narrowed on 2026-10-05, settling
[#592](https://github.com/trulsjo/realistic-fusion-refreshed/issues/592). The rule for a note's
`## Current figures` table was added on 2026-10-06 (#602). What the last rule says of the plugin
pass was changed on 2026-10-07, when Truls's verdict on #593 had it run on every pull request. A
rule for the session that writes a fix was added on 2026-10-07 (#632), and widened on 2026-10-08
(#637) to the session that writes a ticket or a retrospective. A rule for the older text a fix
leaves behind was added on 2026-10-09 (#663), and narrowed the same day for a fix that only
corrects a count (#665).

## A review before the pull request, and the plugin pass after it

The opening of that section until 2026-10-10.

Decided by Truls, 2026-10-05, settling
[#592](https://github.com/trulsjo/realistic-fusion-refreshed/issues/592), under the name "One review
before the pull request". On 2026-10-07 he reversed the part of it that gave the section that name:
the plugin pass, which ran only when it was asked for, runs on every pull request. The verdict is in
[a comment on
#593](https://github.com/trulsjo/realistic-fusion-refreshed/issues/593#issuecomment-6037668590) and
was written here by #627.

## Amendments since 2026-10-10

One line for each, newest last. The passages above are not edited.

- **2026-10-10, #672.** This page and [`code-review-evidence.md`](code-review-evidence.md) were
  moved out of `code-review.md`, which keeps each rule and a sentence of why. Both pages are
  wrapped at 100 characters and are in section 12's list.
- **2026-10-10, #671.** The fourth rule gained a paragraph: a commit body on a branch takes its
  reason from the ticket and leaves what the change says to the diff. Step 1 of the pre-PR review
  skill carries it out.
- **2026-10-10, #670.** The fourth rule gained a paragraph: the main session's own cost goes in
  the pull request's body, read with `tools/review-usage.py`, and in neither table. Step 6 of the
  skill carries it out.
- **2026-10-10, no ticket: Truls's verdict on the fourth rule's first revisit.** The plugin pass
  stays on every pull request. The rule is next revisited at ten more routine rows or at the first
  five that touch a mod, whichever comes first. He saw the grades of the ten routine rows, ruled
  the third finding on #628 not serious and let the others stand.
- **2026-10-11, #667: Truls's decision on which files have a wrap width.** `CLAUDE.md` and
  `scripts/CLAUDE.md` are wrapped at 100 characters and are in section 12's list, which is now
  seven paths, each named. A file off that list has no width: a long line in it is not a finding
  and a reviewer does not report one. The Python under `tools/` is such a file.
- **2026-10-11, #626: Truls's decision on the plugin pass's scoring step.** One verifier for all of
  a pass's candidates replaced the scorer for each, and gives a verdict of real, not real or not
  verified, and no number. The session does the plugin's three steps before the reviewers itself.
  The first rule was renamed from "The threshold gates the comment, not the report" to "The verdict
  sorts the comment, not the report", and the link to it in the first passage above was changed to
  match, and no other word there. `/plugin-pass` holds the procedure. The pre-PR reviewer's own
  scores stay, and the verifier is judged at the fourth rule's next revisit. "Should the pass run as
  one workflow so its cost is reported" was closed as answered by `tools/review-usage.py` (#661).
  The fourth rule also gained a sentence that is not one of his ten decisions: a candidate found
  real or not verified is fixed, or left with its reason written in the pull request's body. It is
  the session's wording, and his to correct.
- **2026-10-12, #589.** The fourth rule gained a paragraph: a probe's raw output is its last
  report in `.probe-reports/`, and a figure is checked against that file. Step 2 of the pre-PR
  review skill carries it out. No one ruled on it; the ticket was `ready-for-agent`, and the
  wording is the session's.
- **2026-10-12, #653: Truls's decision on the exception #650 wrote.** A finding raised while the
  pre-PR reviewer confirms the fixes has its fix held and confirmed with the plugin pass's fixes,
  whatever it scores; one at 75 or over no longer gets a message of its own before the pull
  request opens. Holding moves the confirmation and skips none of it, and the plugin pass reads the
  held fix first. A defect from the reviewer's unchecked list still gets a message of its own. Step
  4 of the pre-PR review skill carries it out, and a score now decides nothing in that skill.
- **2026-10-12, #657: Truls's request of 2026-10-09.** The second rule's paragraph on a ticket's
  evidence gained the alternative: a statement that was not read from its source is marked as an
  account. Its own sentences were not changed, so there is no old wording to keep. The commit-body
  rule the same ticket names is the shared commit convention's and gained no second statement here;
  `CLAUDE.md`'s *What a body has to name* and its example were read against it and left.
- **2026-10-12, #651.** The fourth rule gained a paragraph and five items: the plugin pass's
  reviewers and its verifier work in a worktree that is not the session's, by the Agent tool's
  isolation, or where a hook refuses that in one the user makes. Steps 1, 2 and 4 of
  `/plugin-pass` carry it out. The ticket was `ready-for-agent` and the rule's wording is the
  session's. **Truls ruled on one thing, the same day:** inside herdr, where the hook refuses the
  session's own `git worktree add` too, the user makes the worktree; of the other three routes
  put to him, the shared checkout on a strict brief is what the pass falls back to.
- **2026-10-14, #691: Truls's verdict on the fourth rule's second revisit.** The plugin pass
  stays on every pull request, and the rule is next revisited by the same trigger, ten more routine
  rows or the first five that touch a mod, counted from the row after #690's. He was shown the ten
  rows' figures summed, not each row's grade. He also judged the verifier, as #626 set: it stays,
  and is judged again at the next revisit.
- **2026-10-14, #696.** The second rule gained a paragraph: a claim the diff narrows, retracts or
  deletes the subject of is searched for in the tracked files by its meaning and not only its
  wording, and the search is done when the report lists each claim, the files searched and each
  hit. It rests on #694, where the plugin pass found two statements the branch had made false in
  other words. The ticket also named #690, and that is not one: its pre-PR review had raised the
  sentence naming a deleted script, as finding 12, and the plugin pass's verifier found it not
  real. Step 3 of the pre-PR review skill carries it out. The ticket was `ready-for-agent`, and the
  wording is the session's.
- **2026-10-14, #698.** The fourth rule gained *What the next revisit decides*, a list beside the
  paragraph that says when the rule is next revisited, holding the rule and the verifier, and the
  instruction that anything deferred to a revisit is added to it where it is deferred. The
  verifier's paragraph points at the list instead of stating the deferral. The ticket was
  `ready-for-agent`, and the wording is the session's.
- **2026-10-14, #701.** The second rule's paragraph on a fix checked against its source gained a
  ticket among those sources: a claim a ticket makes about an earlier pull request, issue or commit
  is read from it before the implementing session restates it, and where they disagree the source
  wins and the pull request says so. It rests on #700's first pre-PR finding. The rule's head and
  the #637 paragraph name the text that implements a ticket, and `CLAUDE.md`'s pointer to the rule
  names implementing a ticket. The ticket was
  `ready-for-agent`, and the wording is the session's.
- **2026-10-14, #702.** The fourth rule's first two items on where the plugin pass's subagents work
  gained the herdr case: where `HERDR_ENV` is set the session asks for the worktree before it
  spawns, and spawns without isolation. It rests on #700, where the hook refused all five reviewers'
  spawns. `/plugin-pass` carries it out. The ticket was `ready-for-agent`, and the wording is the
  session's.
- **2026-10-14, #699: Truls changed his 2026-10-12 ruling.** Inside herdr the session makes the
  plugin pass's worktree itself with `herdr worktree create`, which the hook allows, and removes it
  with `herdr worktree remove` after the verifier, instead of asking the user for both. The fourth
  rule's first item says so and keeps the earlier route as history; the user's worktree is now the
  fallback where herdr's command fails, as it already was where a hook refuses isolation. Run on
  2026-10-14 with herdr 0.9.4, the command made a branch it named itself, `worktree/<words>`, when
  given none, and has no option for a detached worktree, so the pass names a throwaway branch and
  deletes it after removing the worktree, which leaves the branch behind. `/plugin-pass` carries
  it out. The wording is the session's.
- **2026-10-14, #703.** The plugin pass's half of the fourth rule moved to
  [`plugin-pass.md`](plugin-pass.md), and the fourth rule points at it with when to read it. The
  test that sorted the paragraphs: a paragraph stayed when a pre-PR reviewer, or the session around
  the pre-PR review, acts on it, and moved when only the session running the plugin pass acts on it
  or it is read only when the rule is revisited. So the eligibility check, where the pass's
  subagents work, their descriptions, the verifier, *Measured, not assumed* and *What the next
  revisit decides* moved; when each pass runs, who confirms the plugin pass's fixes, the class of a
  missed finding and the commit-body rule stayed, and so did the verifier paragraph's sentence on a
  candidate found real or not verified, which step 7 of `/plugin-pass` reads there; the moved
  paragraph points at it rather than repeat it. The words moved unchanged but for the ones that
  named the file they now sit outside of: two of those now name `plugin-pass.md` beside
  `code-review.md`, so a pull request's figures go on neither, and Truls's ruling on a false
  sentence in `code-review.md` covers the part of it that moved. The paragraph on the main session's
  own cost stayed, since step 6 of `/pre-pr-review` acts on it. `code-review.md` was 49 656 bytes at
  #700's merge, over a read-budget hook's 45 000 on the machine this was written on, and the pre-PR
  brief has it read in full.
- **2026-10-15, #708.** The second rule's #696 paragraph names a heading, with each link that
  quotes it, among the places a narrowed claim is stated, since every link to a heading repeats its
  words. It rests on #707, where a heading kept stating for every build a claim the branch had
  narrowed to cells built 1H2, and neither pass raised it. The paragraph's own sentence on #707
  carries its figures, as its sentence on #694 does, so `code-review-evidence.md` gains nothing.
  Step 3 of the pre-PR review skill points at the rule and does not restate the list, so it is
  unchanged. The ticket was `ready-for-agent`, and the wording is the session's.
- **2026-10-15, #593.** The second rule reads a figure for a named quantity against every other
  statement of that quantity in the tracked files, and asks that the values agree or that each
  statement says what it measures and names the others as different measures. It is the one class of
  #579's seven plugin-pass findings that Truls gave a line; the other six are one-off, no rule, in
  [a comment on
  #593](https://github.com/trulsjo/realistic-fusion-refreshed/issues/593#issuecomment-6191194343).
  The paragraph carries #579's two figures, as #708's does its case, so `code-review-evidence.md`
  gains nothing. Step 3 of the pre-PR review skill has the reviewer read `code-review.md` whole and
  lists no checks, so it is unchanged. The wording is the session's.
- **2026-10-15, #714.** The second rule has a change that adds or rewords a review rule apply it
  to the case that prompted it, across the tracked files and by the rule's own search where it
  gives one, before its first commit, and the pull request's body list what it found. It sits
  beside the #632 paragraph, which binds a fix, and a rule's example is not one. It rests on #713,
  where three findings came from not doing so, and its paragraph carries them, as #708's does its
  case, so `code-review-evidence.md` gains nothing. Step 3 of the pre-PR review skill has the
  reviewer read `code-review.md` whole, so it is unchanged. The wording is the session's.
- **2026-10-15, #715.** The second rule's reading after the last fix commit names, among the counts
  it reads again, the pre-PR review's cell in the pull request's row of `review-figures.md`: its
  count of findings and how many were fixed and confirmed. The row is written before the last
  confirmation, which can raise more, and on #713 the count went stale twice. `plugin-pass.md`
  says so where it says what a row holds, and step 7 of `/pre-pr-review` lists the command that
  finds the row. The ticket preferred this to leaving the cell to step 7, and the wording is the
  session's.
- **2026-10-15, #716.** Truls decided three things on #716 on 2026-10-15, in [its
  comment](https://github.com/trulsjo/realistic-fusion-refreshed/issues/716#issuecomment-6200973092):
  this page keeps restating a rule, and a rule's line here is written at the reading after the last
  fix commit, from its final wording, and not in the commit that changes the rule; a comment that
  records his decisions on a ticket records what he decided, and leaves the session's wording to the
  pull request, which `issue-tracker.md` now says; and the pull request's body is left out, since
  that reading already rewrites it. The rest is the session's, from the pre-PR review of #719: the
  line is written first in that reading, committed, `scripts/ship-check.ps1` is run again, the line
  is sent to the pre-PR reviewer as a fix is, and the reading waits for the answer. The comment
  leaves `code-review-evidence.md`'s timing out of the decision, and it stays. The wording is the
  session's, and step 7 of `/pre-pr-review` carries the line out. These four lines are the first
  written that way.
- **2026-10-15, #717.** The paragraph on a file with no width says `tools/rewrap.py` refuses to
  rewrap one, reading the list from section 12. The tool reads section 12's `$WRAPPED`, so the two
  lists cannot differ, and its `--self-test` fails when a wrapped file is refused or another is
  not.
- **2026-10-16, #720.** Truls decided on #720 on 2026-10-16, in [its decision
  comment](https://github.com/trulsjo/realistic-fusion-refreshed/issues/720#issuecomment-6210947744),
  to take the modpack's three claim grades, *Measured*, *Read from source* and *Inferred*, with
  their rules of review, for `docs/adr/` and `docs/research/` only: new prose there, and any
  paragraph a change edits. Nothing is graded retroactively, review enforces it and no gate does,
  and the text lives on the tools repository's shared page rather than in `GLOSSARY.md`. In #720's
  later comments of the same day he settled details of the implementation, among them: the pin moves
  to `0125895`, the shared page's rules are five and not four, the paragraph links to them without
  restating or counting them, an edited paragraph is graded whole, and the pull request's body says
  the cases that prompted the rule are out of its scope. He then chose, in a correction, to put this
  line at the reading after the last fix commit (#716) and the measurements on
  `code-review-evidence.md`. The second rule's paragraph states the scope and links to the page at
  the pinned commit, and the evidence page lists the six escapes the decision names. The wording is
  the session's.
- **2026-10-16, #722: Truls's verdict on the fourth rule's third revisit.** The plugin pass
  stays on every pull request, and the rule is next revisited by the same trigger, ten more routine
  rows or the first five that touch a mod, counted from the row after #721's. He was shown the ten
  rows' figures summed, not each row's grade. He also judged the verifier: it stays, and both it and
  the rule are judged again at the next revisit, which [his comment on
  #722](https://github.com/trulsjo/realistic-fusion-refreshed/issues/722#issuecomment-6214875076)
  records.
- **2026-10-18, #629: Truls ruled on the wording of the cut.** A routine row is one for a pull
  request opened after the verdict of 2026-10-07, which `plugin-pass.md` had given as its own
  reading of the verdict's "opened from 2026-10-07 on". [His reply on
  #593](https://github.com/trulsjo/realistic-fusion-refreshed/issues/593#issuecomment-6249100930)
  records it, and the verdict's comment is left as written. The two grades #629 also asked about,
  #628's and #633's, he had seen on 2026-10-10.
- **2026-10-16, #610: Truls took all four differences of the modpack's review rules.** [His decision
  comment](https://github.com/trulsjo/realistic-fusion-refreshed/issues/610#issuecomment-6210061846)
  records them. The pre-PR reviewer gives its findings no score, for this repository's reason, that
  since #653 a score decided nothing, and `code-review.md` says beside the rule how that differs
  from the modpack's; its findings table loses its score column, an unfixed finding gives its
  reason, and a new row of `review-figures.md` says "left unfixed: <reason>". Under *Treat a
  quantifier as an instruction to enumerate*, a fix that adds a figure re-walks every quantifier
  covering the place it lands. A change that alters a rule has every sentence of that rule's section
  read against the new wording, as its own paragraph after the supersede rule, with #594 as the
  local case. The sentence on what the plugin's reviewers read gives its source, the installed
  plugin's `commands/code-review.md`, read 2026-10-16, and says why it carries no grade. The wording
  is the session's.
- **2026-10-16, #724: Truls added an item to what the fourth rule's next revisit decides**: whether
  the review's findings on its own records are counted apart from its findings on the change.
  `plugin-pass.md` says which findings count as on records, that the wording is his to correct, and
  that the split is not applied to rows already written. The wording is the session's.
- **2026-10-19, #730: Truls ruled how a pull request body carries the pr template's three
  headings here**, in a grill recorded on #730. The headings themselves he had ruled the same day
  in a grill recorded on trulsjo/grado-factorio-modpack#320, which reaches this repository. The
  fourth rule of `code-review.md` says that the body names a commit of the branch by its subject in
  quotes and not by its hash, that the body is checked with the shared `pr-body-check.ps1` before
  each time it is sent, and that the review sections stand below the three headings. Its second
  rule has the reading after the last fix commit name its head by its subject. The tracker page
  states the headings and the check. The wording is the session's.
- **2026-10-20, #738: the pr skill fills the body's three headings.** Truls asked for the ticket
  after #737's body, written by hand, passed the body check without the template's shape, and told
  the session that filed it to post its agent brief and move it to `ready-for-agent`, which it did.
  The fourth rule of `code-review.md` says the headings are filled by invoking
  `mattpocock-skills:pr` before the first `gh pr create`, and by hand to that template's shape where
  it is not installed, which it lists: a diagram, diff-sketch or tree, **Before:** and **After:**,
  and **Door:** and **Blast Radius:**. Step 6 of `/pre-pr-review` invokes it. No check reads that
  shape, and one that did would be a new rule. The wording is the session's.
- **2026-10-22, #752: a checked hit quotes the words it was checked on.** Truls had the ticket
  filed from #750's retrospective, choosing it and #751 from its candidates. On #750 the pre-PR
  reviewer's search by meaning listed `bench-fluid-links.ps1` as "(generic)", and the plugin pass
  found that file stale. The second rule's #696 paragraph says the search is done when each hit
  listed as checked quotes the words it was checked on, and that a hit listed by its file's name or
  its kind alone is not yet checked. The brief in step 3 of `/pre-pr-review` asks for the quote. No
  gate reads it. The wording is the session's.
- **2026-10-22, #755: both passes read against the merged `main`.** The ticket was filed from #754,
  where a reviewer read a diff against a local `main` nine commits behind. The fourth rule's list of
  what the pre-PR review is handed says the diff is against `main` with the local one first brought
  up to `origin/main`. `plugin-pass.md` says the session does the same before the plugin pass and
  every brief says to read the change with `gh pr diff`. Step 1 of each skill runs `git fetch origin
  main:main` and stops when it fails. On 2026-10-23 the plugin pass on #757 found that the fetch
  made step 1's "Nothing else stops the pass" false. The session amended the step and the
  eligibility rule's "for nothing else" alike: `plugin-pass.md` now says the pass stops for nothing
  else about the pull request. No gate reads it. The wording is the session's.
- **2026-10-23, #758: neither pass fetches into the local `main`, and the pre-PR review reads
  against `origin/main`.** Truls asked for the ticket in the session that merged #757, as that
  session's transcript shows, after `git fetch origin main:main` refused there to fetch into a
  `main` checked out in the repository's folder. The rule's list in `code-review.md` now hands the
  pre-PR reviewer the diff against `origin/main`, fetched first, and says why not the local `main`.
  `plugin-pass.md`'s fetch bullet now says the brief, not the fetch, keeps a subagent off a stale
  local `main`, and that the fetch is for step 7 of `/pre-pr-review`, which fetches nothing
  itself. Step 1 of each skill runs `git fetch origin main` and stops when it fails.
  `/pre-pr-review` reads the branch against `origin/main` in steps 1, 2, 4 and 7, and `CLAUDE.md`
  and `scripts/run-gates.ps1` give the markdown-only test the same way. No gate reads it. The
  wording is the session's.
- **2026-10-23, #761: a plugin-pass subagent that stops before it has reported is resumed.**
  Truls had the ticket filed from the retrospective on #757 and #759, as this session's transcript
  shows. On #759 two reviewers stopped on the stream watchdog, one before it had reported.
  `plugin-pass.md` says a subagent that stops before it has reported is resumed and one that has
  reported is left, and step 2 of `/plugin-pass` sends the message, with step 4 pointing at it for
  the verifier. The plugin pass on #764 found the change first made in the skill alone, and the
  session moved it to the page. No gate reads it. The wording is the session's.
- **2026-10-25, #753 and #765: the body check reads the template's four markers.** Truls had #753
  filed on 2026-10-22 to move the tools pin past trulsjo/grado-factorio-tools#188, which gave the
  shared `pr-body-check.ps1` the markers for trulsjo/grado-factorio-tools#185. On that ticket he
  ruled on 2026-10-21 that only **Before:** and **After:** may say none. The fourth rule of
  `code-review.md` says that since #753 the script fails a body missing **Before:** or **After:**
  under Evidence, or **Door:** or **Blast Radius:** under Merge Danger, and step 5 of
  `/pre-pr-review` is done only when the body has them. #738's "No check reads that shape" is no
  longer true. The check runs in `gates.yml` and before each `gh pr create` and `gh pr edit`. The
  wording is the session's.
- **2026-10-26, #780: a claim about another mod is read from its portal entry before it is judged or
  rewritten.** Truls decided it in the ticket's triage, after the plugin pass on #779 judged a claim
  about Durikkan's port from `name-check.ps1`'s help and the fix made the claim false in five
  player-facing texts. The second rule of `code-review.md` has a reviewer or a verifier read
  `https://mods.factorio.com/api/mods/<name>/full` and name the release it read, and a fix read it
  first. The verifier's brief in `/plugin-pass` step 4 and `plugin-pass.md`'s paragraph on the
  verifier say the same. No gate reads it. The wording is the session's.
- **2026-10-26, #781: every commit on a branch is in a diff some pre-PR reviewer was handed, before
  the body is first written.** Truls chose a coverage check over one review of a whole branch, in
  the ticket's triage and again when asked in the session that implemented it, after #779's port
  commit had been handed to no reviewer when the session went to open the pull request. The fourth
  rule has the session keep the subjects of each handed diff's commits, under the branch's name, in
  a file in the git directory, and list `origin/main..HEAD` against them before the body is written
  and after the last fix commit; held fixes and fixes that only correct a count are the commits left
  out. Steps 1, 4, 5 and 7 of `/pre-pr-review` carry it out with `git log` and `LC_ALL=C grep
  -vxFf`. A commit the reviewer's brief excuses is not kept, and step 3's brief excuses none. A
  branch reviewed in parts gets a review for each part, and the fourth rule's definition of the
  pre-PR review takes a part's diff; step 1 is given the part's range before it runs. No gate reads
  it. The wording is the session's.
- **2026-10-26, #782: a fix that adds or widens a load-time `error()` in shipped Lua, or edits a
  tracked `CLAUDE.md`, is put to Truls before it is written.** Truls decided it in the ticket's
  triage, both cases and only these two, after two fixes on #779 settled his calls. The fourth rule
  says so and has the finding's row read `no: waits on Truls` until he answers; step 4 of
  `/pre-pr-review` and step 7 of `/plugin-pass` point at it, and step 6 lists the form. No gate
  reads it. The wording is the session's.
- **2026-10-26, #783: a message that a later commit on the same unmerged branch corrects is left
  when the later message names the earlier commit by its subject and says what it narrows.** Truls
  narrowed #640's reword rule in the ticket's triage, and, asked in the session that implemented it,
  kept `git push --force-with-lease` prompting. The reword stays for a claim nothing later corrects,
  for a correction that names nothing, and for a finding about a commit message itself. The fourth
  rule says so, the #671 paragraph and the reading after the last fix commit read the same way, and
  steps 4 and 7 of `/pre-pr-review` point at it. No gate reads it. The wording is the session's.
- **2026-10-26, #788: a fix that changes what a rule allows has the rule's section read again
  before it is sent.** #785's pre-PR findings 19 to 21 were each a sentence beside #781's rule that
  an earlier fix had made false, and the paragraph that would have caught them, #610's, binds the
  reviewer. The second rule says so, beside #632's paragraph, with the case on the evidence page;
  step 4 of `/pre-pr-review` and step 7 of `/plugin-pass` point at it. Truls said in the session
  that implemented it that it is not his ruling, so it names no one. No gate reads it. The wording
  is the session's.
- **2026-10-26, #793: a claim about the game's API is checked in the game's own reference.** Truls
  decided it in the ticket's triage, after #791's pre-PR reviewer left a `remove_fluid` finding
  unverified and a plugin-pass reviewer could not check it without the 2.1 docs. The pointer goes
  in both review skills' briefs, and not in `code-review.md` or `CLAUDE.md`: `runtime-api.json`
  and `prototype-api.json` in the install's `doc-html`, beside the `bin` that holds the
  `Factorio.exe` that `Resolve-FactorioExe` resolves. The
  verifier's brief in `/plugin-pass` step 4 gives "not verified" for a claim it could not check
  there, and since #796 `plugin-pass.md`'s paragraph on the verifier says the same. No gate reads
  it. The wording is the session's.
- **2026-10-27, #816: a review that plants makes its worktree as `plugin-pass.md`'s worktree
  paragraph makes the pass's, and plants nothing where none can be had.** On #815 herdr's hook
  refused the `git worktree add` the third rule named, and the clone the session improvised failed
  on a long path. Truls decided in the ticket's triage that the rule points at that paragraph,
  which stays the procedure's one home, and approved the wording in the session that implemented
  it, and on 2026-10-28 its revision after the pre-PR review's finding 3; the comments on #816
  record both. `plugin-pass.md` says the third rule uses its paragraph. No gate reads it.
- **2026-10-27, #818: a fix put to Truls under #782 names the source of each claim its wording
  makes.** On #815 he approved a `CLAUDE.md` sentence the pre-PR review then found false, which the
  session had not held against `gates.yml`. The fourth rule says so in the #782 paragraph, with the
  case on the evidence page. Truls approved the wording in the session that implemented it, and on
  2026-10-28 its revision after findings 5 and 6; the comments on #818 record both. No gate reads
  it.
- **2026-10-27, #819: a decision Truls gives in a session is posted on its ticket before a commit
  message or the pull request's body relies on it.** On #815 a commit body's claim of his approval
  could not be verified. Truls decided in the ticket's triage that the comment names the place and
  not the words, and approved the wording in the session that implemented it, and on 2026-10-28
  its revision after finding 7; the comments on #819 record both. The fourth rule says so beside
  the #782 paragraph, and the pre-PR reviewer holds such a claim against the ticket's comments,
  which its brief already has it read. No gate reads it.
- **2026-10-27, #820: a plugin-pass finding the pre-PR review missed has its class named from the
  pre-PR reviewer's own report.** On #815 the session inferred the class, and the reviewer showed
  it false. Truls approved the wording in the session that implemented it; the comment on #820
  records it. The fourth rule says so, and step 7 of `/plugin-pass` points at it. No gate reads it.
- **2026-11-15, #871: on a branch that moves the tools pin, a claim about what a tool can or
  cannot do is checked against the submodule at the new pin as well as against `tools/` and
  `scripts/`.** A branch moves the pin when its diff changes the `vendor/grado-factorio-tools`
  gitlink, and the submodule's own diff between the two commits shows what moved. On #870 the
  pre-PR review's confirmation passed a reason checked against this repository's `tools/rewrap.py`
  alone, which the new pin's `markdown-rewrap.ps1` made false, and the plugin pass's reviewer 4
  raised it. Truls decided in #871's triage that #870's "one-off, no rule" grade is revisited, that
  the rule lives in the second rule and that the pre-PR brief points at it, restating none of its
  reasons. The pre-PR brief has that pointer, with the gitlink as its condition. No gate reads it.
- **2026-11-15, #878: when the plugin pass is over, the session removes each clean worktree its
  own isolated spawns made, or that refused one of them, and every `worktree-agent-*` branch with
  no commit off `origin/main`, earlier sessions' included.** On #876 four isolated worktrees, a
  fifth locked by the session's own process, and six older branches were left, and Truls had them
  removed by hand. Truls decided in #878's triage that a worktree locked by the session's own
  process is unlocked and removed, and that the branch sweep takes earlier sessions' branches. In
  the session that implemented it, on #881, after its plugin pass found the sweep could take a
  live helper's checkout, he narrowed the worktrees to the pass's own; the comment on #878 records
  it. `plugin-pass.md`'s isolation item states it and step 4 of `/plugin-pass` carries it out. No
  gate reads it.
- **2026-11-15, #879: the #716 paragraph says its history line is written after the plugin
  pass's fixes.** On #876 the plugin pass's verifier read that paragraph alone and took the line as
  due before them; the words that place the reading were #663's, in the paragraph before. Truls
  decided in #879's triage that the timing goes in the #716 paragraph alone, and that this page's
  head is unchanged. No gate reads it.
- **2026-11-16, #864: `code-review.md` became a stub page of the shared procedure and rules**, as
  Truls ruled in grado-factorio-tools#332, which #864 carries out. It links
  `code-review-procedure.md` and `code-review-rules.md` in the tools submodule, gives this
  repository's value for each of the procedure's parameters, its threshold the verdict *real* with
  *not verified* beside it, and names the shared threshold and *Prose* checks where its own rules
  lean on them. #657's rule on a statement not read became the four rules of the shared
  `claim-grades.md`'s *Tickets and ruling comments*, which add a figure's command, a quantifier's
  search and a second run of a command that printed nothing; and the pull request's body follows the
  shared `pr-body-convention.md`, whose three ways of naming a branch commit replace the subject in
  quotes alone (#730), at Truls's word on #887's review panel. The pre-PR review is also handed the
  commit messages of its range, a draft of the pull request's body, also at his word there, and
  the shared `code-review-rules.md`, and the session walks the shared absolute-words list before
  the reviewer is started. Its report stays a reply, where the shared procedure has a file: the
  harness refused the reviewer's write of one on the review of #861 to #864. No gate reads it.
- **2026-11-16, #863: comment lines are the exception to #667's no-width rule.** Truls ruled on
  #863, after its pre-PR review found the rule false once the `pre-commit` hook held each staged
  script's, hook's and workflow's comment lines to 100. Prose outside the eight wrapped files keeps
  no width, and a reviewer reports a long comment line no more than a long prose line: the hook
  does. The plugin-pass brief and `tools/rewrap.py` say so too. No gate reads the rule; the hook
  holds the lines.
- **2026-11-19, #883: the pre-PR review's cell in a row of `review-figures.md` is written in the
  reading after the last fix commit and not before, and again after a fix commit that follows it,
  and that fill counts as a fix that only corrects a count.** It reverses the choice the #715 line
  records, which kept a count written at the plugin pass's step 6 and read again later. Commits on
  `main` that counted a row's findings again ran up to #889's row. Truls decided in #883's triage
  that the cell moves and that step 6 of `/plugin-pass` writes the row with the cell open. In the
  session that implemented it, he ruled that the fill goes unconfirmed as #665 allows, though it
  writes words as well as numbers; the comment on #883 records it. On #890 the review panel's fixes
  came after the fill and left it stale, and Truls had the fill made again after any later fix
  commit; a second comment on #883 records it. The second rule's reading and its #665 paragraph
  state it, `plugin-pass.md` gives the open marker where it says what a row holds, and the two
  skills carry it out. No gate reads it.
- **2026-11-19, #884: a body that quotes a `scripts/ship-check.ps1` result is sent only when a run
  on the head being sent passed, on a tree `git status --porcelain` prints nothing for, only when
  that head is the pull request's, and only when the body quotes that run's pass line word for
  word.** On #881 the gate was joined to the body check and the
  send with `;`. Truls decided in #884's triage that the fix is a step of `/pre-pr-review` and not
  a switch on the shared `pr-body-check.ps1`. The pre-PR review of the branch that implemented it
  found the rule stated only in the step. The session added the sentence to `code-review.md`'s
  paragraph on the body, and the line to step 7 of `/plugin-pass`, before asking, and Truls kept
  both; the comment on #884 records it. #890's review panel then found that the gate reads the files
  and not a commit, and that the log named the local head while the send changes the pull request;
  Truls had both closed in the command, the same day. Its second turn found that the first send's
  `gh pr create` chose its own source branch, and that a stale quoted count could be sent before
  step 7 compared it; Truls had the create name its head and the send hold the body to the log's
  line. Two comments on #884 record the four. Step 6 of `/pre-pr-review` carries it out with a log
  named for the head's full hash. No gate reads it.
- **2026-11-20, #892: a review panel's fixes are confirmed by the panel and by the pre-PR reviewer,
  and a finding the pre-PR reviewer raises in confirming them is not held.** On #890 no page said
  who confirms a panel's fixes, and the session sent them to both; the pre-PR reviewer raised four
  real findings there, 19 to 22. Truls decided in #892's triage that both confirm them; the comment
  on #892 records it. The pre-PR review of the branch that implemented it found that a finding
  raised in that confirmation has no later message to wait for, as one raised in confirming the
  plugin pass's fixes has none, and the paragraph says it is not held. The fourth rule states it
  with #819's timing for a choice between a finding's routes and #883's reading after a later fix
  commit, `code-review-evidence.md` has what the confirmation cost on #890, and steps 4 and 6 of
  `/pre-pr-review` carry it out. No gate reads it.
- **2026-11-21, #902: the `pre-commit` hook holds a tool's `#` lines to 100, as it holds a
  script's comment lines.** On #901 a session broke the wrap of a tool's docstring three times,
  and no check held a line in `tools/`: the width rule said the Python there has none. Truls
  decided in #902's triage that the hook gives its comment check `tools/*.py`, apart from the
  docstrings grado-factorio-tools#523 asks the shared check to read; the brief on #902 records it.
  The width rule names the exception beside #863's, `/plugin-pass`'s reviewer brief names it among
  the lines the hook holds, and `.githooks/pre-commit` carries it out. No gate reads the rule;
  the hook holds the lines.
- **2026-11-21, #903: a gate run a body quotes is the head's while the head's tree, the branch's
  `Model-Growth:` lines and `origin/main` are the ones it read, and its log is named for the
  three.** It amends #884's line above, whose log was named for the head's full hash. On #901 six
  rewords left no log named for the head, and after one of them the session showed by hand that the
  run still described the head's files (by its account; that branch is merged). Truls decided in
  #903's triage that the logs go by the tree; in the session implementing it he kept the send's
  check that the head is the pull request's, on the branch's pre-PR review he had the name cover the
  `Model-Growth:` lines section 19 reads and gave a quoted `scripts/run-gates.ps1` run a line of its
  own, and on its plugin pass he added `origin/main`, which sections 17 and 19 read. The triage
  brief and three comments on #903 record them. Step 6 of `/pre-pr-review` carries it out. No gate
  reads it.
- **2026-11-22, #907: a gate run's log is named for the key `scripts/ship-check.ps1` prints of what
  it read, and no page keeps a list of the gate's inputs.** It amends #903's line above, whose three
  parts step 6 wrote out by hand: on #906 that list was wrong twice before it was right. Truls had
  it filed from #906's retrospective; the triage brief on #907 records what it asks. The
  gate's section 22 prints the key and says what the key cannot see, and its
  every-history-read-is-keyed half fails a read of history added outside the functions the key
  covers. Step 6 of `/pre-pr-review` names the log for it. No gate reads the rule.
- **2026-11-22, #908: a long line in a wrapped file is mended with the shared
  `markdown-rewrap.ps1`, and the skill and a split figure with `tools/rewrap.py`.** On #906
  `tools/rewrap.py` split `gh pr create` across a line end, which no gate sees. Truls chose at
  triage that section 12's failures name the shared tool, route (a) in the triage comment on #908.
  On the branch's pre-PR review a line long only by a link, which the shared tool leaves as it is
  (grado-factorio-tools#526), was given its own ways out: a break before the link by hand, or after
  it where it opens the line, or, where it stands alone on its line, a link text with no space.
  Section 12's failures carry it out; no gate reads what the paragraph says of the rewrap.
- **2026-11-22, #914: a sentence saying a case cannot be tested, made or reached, or needs a stub
  or a mock, names what was tried and how it failed**, under *Review the prose, not only the code*.
  On #911 a commit message said `git status`'s exit code had no case, as "no scratch repository
  makes it fail without stubbing git", when nothing had been tried, and a clone whose index is
  forty zero bytes made it fail. Truls placed the rule in this repository's `code-review.md` at
  triage, not in the shared `code-review-rules.md`; the triage brief on #914 records it. It holds
  in tracked prose, a commit message, a pull request's body, a ticket and a reply to a reviewer, and
  a reviewer raises such a sentence that names nothing tried. The fix steps of `/pre-pr-review`
  and `/plugin-pass` and `issue-tracker.md`'s list for a ticket's evidence name it. No gate reads
  it: it is a reviewer's judgement.
- **2026-12-23, #934: `code-review.md` is split by who reads it, and no rule is meant to change.**
  Truls asked for the page to be tightened, with what need not be at hand behind a pointer. It keeps
  the four rules and what a reviewer, or the writer of a fix, a commit or a ticket, needs. The
  session's half of the second and fourth rules is on `review-session.md`, where a rule change goes
  and how the wrapped files are rewrapped is on `changing-review-rules.md`, and the cases the rules
  carried are on the evidence page. The second rule's checks stand under three headings, for the
  reviewer, for both and for the writer. The rules of #593, #602 and #720 were first filed under the
  reviewer's alone and were moved to both on the branch's reviews. Truls ruled, in a comment on
  #934, on the two edits to `CLAUDE.md`'s *Code review* section the reviews asked for, and that a
  false sentence on either new page is serious as one in `code-review.md` is. No gate reads the
  split, and the two new pages are not in section 12's list.
- **2026-12-24, #927: a probe made of a session's own commands and agent spawns gets a records file
  before its note is written**, copied word for word from the session's transcript by
  `tools/session-records.py` into `.probe-reports/`. The note names it and says it is on one machine
  and in no commit, the reviewer is handed it and never the whole transcript, and a figure from such
  a probe with no such file behind it is a finding. #882's probe had left nothing in
  `.probe-reports/`, and two of the panel's findings on #920 were that its note did not name or give
  its records. Truls chose the tracked tool, the directory and that a missing file is a finding; the
  triage brief on #927 records it. The rule is on `review-session.md`, with a sentence and the *Raw
  output* value on `code-review.md`, and step 2 of `/pre-pr-review` carries it out. No gate reads
  it.
- **2026-12-24, #928: a change is held against everything the tickets it closes ask for, and an
  unmet item is a finding though the pull request says that it is unmet.** The four things are the
  ticket's goal, its acceptance criteria, Truls's rulings on it and the items under its triage
  brief's *Desired behavior*, or its *Proposal* where it has no brief. The work, a `Refs` line in
  place of the `Closes` one, or a comment of Truls's on the ticket settles an unmet item; disclosing
  it or rewording a claim does not. On #918 to #920 the pre-PR review raised each gap or a finding
  beside it, and the fix changed the words and not the work. Truls decided the four, the three and
  that the plugin pass's briefs stay as they are, in the triage brief on #928. On the branch's
  pre-PR review an item that can be met only later was given a name of its own, not due yet. On
  2026-12-25 Truls ruled on the review panel's findings and on what their confirmation raised: where
  a ticket's sources disagree, Truls's latest ruling holds, then the latest brief, then the body; an
  item not due yet is unmet if it is so at the body's last edit, and the pre-PR reviewer confirms
  what met it, but for a gate's pass; and an item is exempt by a false statement in the ticket only
  where it cannot apply once that is corrected. The rule is on `code-review.md`, under *What a
  reviewer checks*, and the session's half on `review-session.md`; steps 2 to 7 of `/pre-pr-review`
  carry it out. No gate reads it.
- **2026-12-24, #929: each check a change adds has a failing run behind it, and so has each passing
  run its body or a commit message cites as evidence, or one of two other answers.** For an added
  check that is a run for each thing it is said to hold, as Truls ruled on 2026-12-25 on the review
  panel's finding. Anything else is a finding. The pre-PR reviewer's report lists both, checks the
  author's evidence, and plants a revert only where that holds no failing run. The other answers are
  for a cited pass alone: for prose or help text, or for configuration where no revert applies,
  which is the same ruling's narrowing, what in the change the check would have refused; or why it
  could not have failed on the change, and then citing it as evidence is a finding. On #919 and #931
  the review panel was the first to see that a check or a cited pass could not go red. Truls decided
  on 2026-12-11 who produces the failing run, that the finding has no severity and that no other
  pass's brief changes, in the triage brief on #929, and accepted the answer for prose on
  2026-12-24, in a comment there. On 2026-12-25 Truls ruled there too that the reviewer that
  confirms a fix makes the entry of a check the fix adds, and that a cited pass's failing run fails
  on what the pass is cited for. A run of many gates has an entry for each gate that reads the
  change and one for the rest. The rule is on `code-review.md`, under *What a reviewer checks*, and
  steps 3, 4 and 7 of `/pre-pr-review` carry it out. No gate reads it.
- **2026-12-24, #933: the pre-PR findings cell is filled before the last gate run, and the gate run
  a body quotes for the head is made after the last commit of that reading, the fill among them.**
  The fill is a commit, so a run made before it is not the head's, and a corrected count after it
  moves the head too. On #931 a run made before a fill cost a round of review and one more full run.
  Truls chose on the retrospective of 2026-12-11 that the skill states the order, and not that the
  fill is left out of the key a run's log is named for; #933 records it. The branch's pre-PR review
  found that the first wording let a run start once a stale cell had to be filled again. It found
  too that the order stood in the step alone, and the session gave it a sentence on
  `review-session.md`, as #884's rule was given one on its page. On 2026-12-25 Truls had the review
  panel's findings fixed, and what its confirmation raised: the run is made after the last commit of
  the reading and not of the fill alone; a run the body gives as made on another commit, or on a
  planted revert, is not made again on the head, and is named with its commit, and with the revert
  where one was planted; and while the cell is open, or says other than the body's table, no gate
  run is made for the body but a `ship-check.ps1` run for one that quotes it. The rule is there,
  under *The reading after the last fix commit*, and step 7 of `/pre-pr-review` carries it out. No
  gate reads it.
- **2026-12-24, #926: each refusal of an isolated spawn on a plugin pass is recorded in a comment on
  #882**, with its text, how long each isolated spawn of the pass took, the pass's number and what
  worktrees, `worktree-agent-*` branches and leftover folders existed before the first spawn. A pass
  that uses isolation lists those before it spawns, whether or not a refusal follows. #882's probe
  had found no refusal, and #935's pass then had two. Truls decided in the triage brief on #926 that
  neither of the two inferences the ticket names is probed, that each refusal is recorded on #882,
  with what, and that he takes the question up again after three more passes with a refusal. The
  branch's pre-PR review found that a wording of the session's left a hook's refusal out, where he
  had ruled on each. The rule is on `plugin-pass.md`, under *What the session does*, and steps 1 and
  4 of `/plugin-pass` carry it out. No gate reads it.
- **2026-12-25, #947: Truls's verdict on the fourth rule's fourth revisit.** The plugin pass
  stays on every pull request, and so does the verifier. Findings on the review's own records are
  not counted apart, which settles what #724 left for this revisit. The rule is next revisited at
  the fiftieth row after #943's, whatever the rows touch, in place of ten routine rows or five that
  touch a mod. The revisit had been due since #743's row and nothing raised it, so `/plugin-pass`
  now opens a ticket labelled `ready-for-human` when the next one is due. [Truls's comment on
  #947](https://github.com/trulsjo/realistic-fusion-refreshed/issues/947#issuecomment-8074404304)
  records the four, and that counting from the row after #943's is the session's reading. Truls was
  shown sums and splits of the rows' figures, not each row's grade. The step's first wording took
  #947 itself for the next revisit's ticket, and the branch's pre-PR review found it.
