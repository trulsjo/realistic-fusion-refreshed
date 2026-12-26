# Code review rules — what they were measured on

The measurements and the cases behind the rules of [`code-review.md`](code-review.md) and the two
pages that hold parts of them, [`review-session.md`](review-session.md) and
[`plugin-pass.md`](plugin-pass.md). Each section but twenty-eight was part of `code-review.md` and
is as it stood there, so "this file" in one is `code-review.md`, and "this rule", "this paragraph"
and "the paragraph above" are that file's. All but five of those were moved on 2026-10-10 (#672),
the one on what the threshold dropped on 2026-10-11 (#626), and the four whose headings open "Cases
the" on 2026-12-23. The twenty-eight written for this page are the ones for #651, #653, #670, #671,
#720, #753, #755, #761, #780 to #783, #788, #813, #816, #818 to #820, #878, #879, #892, #914, #926,
#927, #928, #929 and #933, the ones on the verdicts of 2026-10-10, 2026-10-14, 2026-10-16 and
2026-12-25, the one on the wrap width and the one on what the scores decided. What each pull
request's two passes found and cost is on a third page, [`review-figures.md`](review-figures.md).

**Read this page** when a rule is revisited or doubted, and when the case behind a rule's ticket
number is wanted in full. Reviewing a branch does not need it. **The rule is the one
`code-review.md`, `review-session.md`, `plugin-pass.md` or `changing-review-rules.md` words**: where
a passage here states one, that page's wording is the rule and this is what it rested on. **A new
measurement is added here**, under the rule it is evidence for, in the commit that changes the rule.

## Review the prose, not only the code

### Measured, not assumed: #230, #328 and #329

The section *Measured, not assumed* of that rule, until 2026-10-10.

**#230 passed a first review, a full verification pass and a poison test of every gate it added,
and a second review then found four more defects — three of them wrong prose about correct
measurements.**

| finding | shape |
|---|---|
| "not one of the six ratios clears the 1.35× floor" | **falsified by a table two paragraphs below it in the same commit** — four of six do |
| #34's "20 to 50 reactors pays well under 1%" | 1.45% at fifty collected reactors, in the sentence that called itself the one needing no correction |
| the ADR's "at 2.5 µs neither lever is worth pulling" | a superseded figure left standing in a permanent decision record |
| the `-Mixed` blanket gate's threshold of literal `1` | a real code defect: a regression idling 109 of 110 blankets would have passed |

The first round of the same review had already caught the one that mattered most, and it was also
invisible to every gate: at the default `-Gap 5` a five-tile fitting reached half a tile into the
next row's pairing area, so **every reactor from row 1 on paired with the row above's fitting**. The
cost barely moved, so no figure looked wrong — and a complete set of measurements had to be thrown
away and re-taken. Nothing errored, and nothing could have.

**And the same shape again, one level up.** Three review rounds in one session on 2026-09-12 and
-13 each let a superseded claim through, and every one of them sat in a file the change never
opened while the change's own file was correct. Each was found by a reviewer reading a file outside
the diff — which the rule, as it then read, did not ask for. That is what widened it; see
[#331](https://github.com/trulsjo/realistic-fusion-refreshed/issues/331).

| round | what escaped | where it was |
|---|---|---|
| [#328](https://github.com/trulsjo/realistic-fusion-refreshed/pull/328), round 1 | 7.01 µs and 6.33 µs per reactor, and 8.41% of a tick, all inflated by the census walk | **ADR 0005** — the change edited `borrowed-base.md` and `bench-reactors.ps1` |
| [#328](https://github.com/trulsjo/realistic-fusion-refreshed/pull/328), round 2 | *"the rig control reproduces the record … 1.16×"*, a clean figure compared against a contaminated one | **`reactor-runtime-cost.md`** |
| [#329](https://github.com/trulsjo/realistic-fusion-refreshed/pull/329) | *"#235 is open … still that ticket's to settle"*, and the spike still called "the borrowed base's own Lua" | **`reactor-runtime-cost.md`** again |

The third scored 75 against the 80 posting gate partly *because* the rule said "file" — the scorer
noted the wording did not obviously reach across them.

**What that says about where to look.** Three of five defects across two rounds were claims rather
than code. This repository writes long prose deliberately — the reasoning is the deliverable, and
`CLAUDE.md` says verification here is by running the game rather than by reading. Both of those make
unchecked prose the most likely place for a wrong thing to survive, because running the game cannot
contradict it.

### A ticket and a retrospective written from memory (#637)

Under the rule that a ticket's evidence and a retrospective's are read from their source.

- **A ticket: #632's own body.** It was written without opening the pull requests it cites and was
  wrong on two facts. It said a fix on #607 added a false sentence, where the fix corrected one row
  of a group and left the others. It said three of #628's five plugin findings came from one fix,
  where it was two. The session that implemented #632 wrote the right
  facts into the paragraph above, and the pre-PR reviewer on #633 checked them there. No rule asked
  for that: the ticket's evidence was read because the change restated it.
- **A retrospective: the one run on 2026-10-07 after #633.** It said the session "did nothing else
  with" the list of things the pre-PR reviewer had not checked. #633's body shows the session
  checked the three pull request bodies the reviewer named. The candidate's facts were read from
  the pull request before #636 was published from it, and #636 states what the body says.

### What a message to the reviewer cost on #664 (#665)

Under the rule that a fix which only corrects a count goes unconfirmed.

The reason is what a message costs. On #664, the first use of the reading, it found one thing: a
row of `review-figures.md` that said 15 findings and 14 fixed, where the reviewer had by then
raised 17. The fix changed one cell, and confirming it cost about what confirming a round of fixes
does. Read from the reviewer's transcript on 2026-10-09, over the requests each message took:

| The session's message | Requests | Tokens |
|---|---|---|
| the first review | 11 | 1 623 969 |
| the fixes after the first review | 4 | 782 832 |
| the diff after the plugin pass | 4 | 846 067 |
| the fixes of findings 16 and 17 | 3 | 660 802 |
| the one changed cell | 3 | 669 308 |

That cell's fix also changed words beside its two numbers, so this rule would not have covered
it as it was written. Its two numbers alone would have gone unconfirmed.

### Older text that a later commit made false, on #656 (#663)

Under the rule that what a fix leaves behind is read again after the last fix commit. "This kind" is
older text on a branch that a later commit made false without touching it.

Three of #656's 22 pre-PR findings were of this kind, and the reviewer raised all three in its last
confirmation, the one of the plugin pass's fixes:

| Finding | What the text said | What had made it false |
|---|---|---|
| 19 | this file's "Across the seven rows of the second table, read 2026-10-09" | the table gained an eighth row that day, #656's own |
| 20 | a commit message's "A loop body is no longer judged" | the fix for the plugin pass's finding F, which corrected that claim |
| 22 | the body's "prints `32 of 32 cases judged as wanted.`" | later fixes added cases, and the last commit printed 34 of 34 |

Six of the 22 were raised in a confirmation and not in the first read: 17 and 18 while the fixes
were confirmed, and 19 to 22 while the plugin pass's were. #656's body has the table.

### Claims later corrected in ADRs and research notes (#720)

Truls took the claim grades for `docs/adr/` and `docs/research/` on 2026-10-16, in [#720's decision
comment](https://github.com/trulsjo/realistic-fusion-refreshed/issues/720#issuecomment-6210947744).
The test was whether this repository's own history showed a few real escapes, not one. The comment
counts about eight: seven in those two directories and one on the review pages. It names six, and
each one's correction is recorded in the file it was made in:

| File | Kind, as the comment names it | The correction, in its own words |
|---|---|---|
| `docs/research/energy-containment-probe.md` | an inference written as a measurement | "an inference dressed as a measurement" |
| `docs/adr/0012-reactor-signals-need-a-companion-entity.md` | an inference written as a measurement | "The one claim here that was reasoned rather than measured turned out to be false" |
| `docs/research/reactor-runtime-cost.md` | an inference written as a measurement | "so the output-box row was an extrapolation" |
| `docs/adr/0011-per-reactor-simulation-fluid-coupled.md` | a cause joined to a measured effect | "The premise of that decision was measured and is false. Corrected 2026-08-19 (#73)." |
| `docs/adr/0015-the-d-d-tier-is-a-breeder.md` | an untested premise | "The premise of that question was measured and is false. Corrected 2026-08-20 (#70)." |
| `docs/research/hidden-prototypes-by-lane.md` | a count drawn from a filtered search | "A first version of this note said four items and NINE recipes" |

The other two, one in those directories and one on the review pages, are counted by the comment's
account and not named there, and were not re-read here. The comment also says the other errors the
review pages record are out-of-date figures, which the grades do not catch.

### Three sentences a fix left false, on #785 (#788)

#785's pre-PR findings 19, 20 and 21, as its body's findings table gives them, each `yes,
confirmed`:

| # | Finding | Where |
|---|---|---|
| 19 | the brief calls every diff the one against `origin/main`, and its markdown-only test reads only the part | pre-pr-review step 3's brief |
| 20 | the pre-PR review's definition names only the diff against `origin/main` | code-review.md, the fourth rule's list |
| 21 | the definition's opening reads as one review by one subagent per branch | code-review.md, the fourth rule |

Each was a sentence beside #781's rule that an earlier fix on the branch, one that let a review take
part of a branch, had made false and not touched. By #788's account, and not re-read here, each fix
went to the reviewer in a message of its own, with its whole context again. The paragraph on a
change that alters a rule (#610) would have caught all three, and it binds the reviewer; step 4 of
`/pre-pr-review` had the session read, of the second rule, only #632's paragraph before it wrote a
fix.

### A history line taken as due before the plugin pass's fixes, on #876 (#879)

Under the paragraph on a change to a rule and its line on `code-review-history.md`. Read from #876's
plugin-pass comment of 2026-11-15, posted at 17:44 UTC, on 2026-11-15.

- **The verifier found the missing line real.** Its evidence, as posted: "the #716 paragraph
  requires it at the start of the reading after the last fix commit, and the verifier took that
  reading to have happened, since the head carries the pre-PR review's fix commits."
- **The session posted the verdict with its own reading beside it**: "the #716 paragraph places
  the line at the reading after the last fix commit, 'the plugin pass's fixes included', which has
  not been made yet."
- **The words "the plugin pass's fixes included" were the paragraph before**, #663's, which places
  the reading. The #716 paragraph said "at the start of this reading" and nothing of when that is.

### A case called untestable with nothing tried, on #911 (#914)

Under the paragraph on a sentence saying a case cannot be tested. Read from #911's commits and its
pull request's body, on 2026-11-22.

- **The claim.** The commit "make the half's shallow and unborn fixtures what they say", as first
  written, ended: "git status's own exit code has no case: no scratch repository makes it fail
  without stubbing git." It named nothing tried.
- **What made it fail.** The case `scripts/ship-check.ps1` now plants in the
  read-key-follows-its-inputs half writes forty zero bytes over a scratch clone's `.git/index`,
  after which `git status --porcelain` exits non-zero and prints nothing. #911's body: "it was first
  left, on the grounds that a scratch repository could not make it fail without stubbing git. Fable
  showed in turn 4 that a corrupt index does, and the case was added."
- **What it cost.** The message was reworded to say a later commit gives the case one, which meant a
  rewrite of the branch and a force-push, and by #914's account a turn of the panel's. The body's
  findings table has Fable 10 confirmed at the panel's fifth turn.

### Three closed tickets with an item left unmet, on #918 to #920 (#928)

Under the item on what a change is held against. Read on 2026-12-24 from the three tickets, the
three pull requests' bodies and the review panel's combined comment on each. In each, the pre-PR
review raised a finding on the gap or beside it, and its fix changed what was said, not what was
done; the panel then raised the gap.

| Pull request | What the ticket asked | The pre-PR review's finding, and its fix | What settled it |
|---|---|---|---|
| #918 | #865's brief, under *Desired behavior*, lists `docs/agents/issue-tracker-evidence.md` among the places where a reference to a deleted script is removed or reworded, which the change did by naming the shared one beside it, and a criterion has a `git grep` that prints only references to the shared scripts, which it left unmet | 11: the grep's third hit, that page, "departs from the criterion, and the body did not say so". The body then said so | the panel's finding I, on which Truls ruled that the page keeps its mention. The ruling is in the panel's comment on the pull request and in none on #865, so it would not settle the item under this rule until it was posted there |
| #919 | #873's brief, under *Desired behavior*: section 15's stand-in "gets the same comparison" | 1: the stand-in was said to compare the game with the floor, "though it has no info.json and compares nothing". The claim was corrected | the panel's finding F: the comparison was built |
| #920 | #882's goal, that something records what makes the Agent tool refuse, and a criterion asking for the refusal texts and lock lines | 11: a commit's subject "names a cause the note does not find". The subject was reworded | the panel's finding A: `Closes #882` became `Refs #882` |

What the review panel of #939, the pull request that added the item, found in its wording on
2026-12-25:

- **An item that rests on a false statement.** The first exception for one let a pull request excuse
  work the ticket still needs by naming a false statement beside it. The panel's example, which is
  made up: a ticket asks for the one deprecated call to be replaced and names the wrong file.
- **Two sources of one ticket that disagree.** #865's triage brief lists "Moving the tools pin" as
  out of scope, and Truls's comment on the ticket later the same day, 2026-12-07, has the branch
  move it. The first wording did not say which of the two a change is held against.
- **An item given as not due yet.** The first wording gave such an item no end, and nobody to
  confirm what met it, so one that was never met would have stood as listed: a fourth way round the
  three things that settle an unmet item.

### Checks that could not go red, on #919 and #931 (#929)

Under the item on the failing run behind a check. Read on 2026-12-24 from the review panel's
combined comments on the two pull requests. Neither the pre-PR review nor the plugin pass raised A
or B on #919, or D on #931; I and M are on a check written after both.

- **Checks a branch added, on #919.** The panel's findings A and B were on a self-test half that
  stayed green while the code it was meant to hold was broken or gone: with `Start-RunReport`'s
  write of the floor line removed (A), and with the line's reasons swapped (B). The fix of A added a
  check to section 15, and I and M were on that: it passed with a warning naming 0.0.10 where 0.0.1
  was planted (I), and with the line written to the stand-in's report alone (M). A check that comes
  with a fix is one the reviewer's first lists cannot hold.
- **Passes a body cited, on #931.** The panel's finding D: the body gave `dated-line.ps1 -SelfTest`
  and `compare-sheets.py --self-test` passing as evidence for #924's fix, and on this machine both
  still passed with the fix removed. Each self-test then asserted its scratch repository's
  `core.hooksPath`, and fails without the line that sets it.
- **A pass that fails for another reason.** The review panel of #940, the pull request that added
  the item, gave a made-up case on 2026-12-25: a change that holds a fix and a repair of a Markdown
  table. With the whole change reverted a gate goes red on the table, and shows nothing of the fix
  it was cited for.

### A fill that moved the head off the quoted gate run, on #931 (#933)

Under the reading after the last fix commit, on the findings cell. Read on 2026-12-24 from #931's
body, from #933, the ticket filed from the retrospective of 2026-12-11, and from the bodies and
commits of #938 to #942; and, on 2026-12-25, from the reviews of #943 and Truls's rulings on #933.

- **A run quoted before a fill.** The body quoted a full run on "fill #931's pre-PR findings cell".
  The confirmation of two findings then made the cell stale, and the pre-PR reviewer's finding 18
  was that filling it again moves the head off the quoted run. That cost one more round.
- **A run stopped for a fill.** After the review panel's fixes the session started a full run on the
  head and had to stop it, because the fill was still to be committed, as #933 records. The run
  the body then quoted, on "fill #931's pre-PR findings cell a third time", took 14 minutes 49
  seconds.
- **The order kept.** #938 to #942, of 2026-12-24, each filled the cell first, and the body of each
  quotes one passing full run, on the commit that filled it. None of the five had this rule yet.
- **A run older than the reading's last commit.** The first wording had the run made after the last
  fill. The review panel of #943 found that the same reading commits a fix that only corrects a
  count, and that a run made between the two is not the head's.
- **A run the head cannot repeat.** Step 7 had each command the body quotes output from run on the
  head. The panel found that this took in a run the body names as made on an older commit, or with a
  revert planted.
- **A body that could not be sent.** The review panel of #943 had the bar on an early run reach
  whichever gate the body quotes. The pre-PR reviewer then found, on 2026-12-25, that `/plugin-pass`
  edits the body while the cell is open, and that one quoting `ship-check.ps1` goes out only with a
  passing run on the head (#884), which the bar did not allow.
- **A bar with no start.** The sentence that then allowed that run had no other made for the body
  before the reading's last commit. The pre-PR reviewer found the same day that this barred the run
  step 2 of `/pre-pr-review` has made before the review, when the pull request has no row yet.
- **A revert named without its commit.** `/plugin-pass` then had a quoted run named with a commit or
  a planted revert. The panel found that a run named by the revert alone cannot be made again.

### Cases the second rule carried until 2026-12-23

Moved word for word when `code-review.md` was shortened, each under the rule it was beside. The
rules themselves are on `code-review.md`, `review-session.md` and `changing-review-rules.md`.

- **Every sentence of an altered rule's section is read (#610).** On #594 the plugin pass's second
  finding was rule 1's explanation still calling a finding at 75 "discarded by construction" after
  the change had such a finding posted, and in the modpack two sentences beside an amended threshold
  rule were left reading the old way.
- **A narrowed claim is searched for by its meaning (#696, #752).** On #750 the pre-PR reviewer's
  report listed `bench-fluid-links.ps1 (generic)` among its hits, as its transcript shows. That
  file's help and a comment still said the output-into-`input-output` sink is "this mod's
  heater-to-reactor" link, and a printed label called it "this mod's plasma link", which #740 had
  made false. The plugin pass raised it. On #694 the plugin pass found two statements the branch had
  made false in other words, `GLOSSARY.md`'s Sub-ignition entry and the brownout report's quoted
  check, and the pre-PR review had passed both. On #707 (2026-10-15) the branch narrowed to cells
  built 1H2 the claim that an unpowered reactor falls to the floor on a full line. The pre-PR review
  found four other statements of it and its confirmation two more (#707's findings 2 and 17), and no
  pass raised the heading of the section that reads it. The heading stated the claim for every build
  and was linked from four Current figures rows and three sentences, as the diff of `f3238c5` shows:
  the commit that renamed it on the branch before the merge, by its hash on `main`.
- **A named quantity's other statements (#593).** On #579 the branch gave the He3-He3 three-pipe
  line's fill as tick 151 531 in `docs/research/plasma-input-box.md` and 151 562 in `quality.md`:
  the first is the box first at 99.9% of 3000, the second the end of the first heater cycle to close
  there. Each note said what its own figure measured, and neither named the other's as a different
  measure. The fix in `54c663d` named it in `plasma-input-box.md`, and #713 named it in `quality.md`
  and in `docs/research/exchanger-coverage.md`, which had given 151 562 since 2026-10-04. The pre-PR
  review passed it and the plugin pass raised it at 75.
- **The fixed state is reviewed (#592).** Since 2026-10-05 (#592) the reviewer that raised a finding
  confirms its fix, and from then until 2026-10-07 that was all that was *required* of the fixed
  state, which is narrower than a round. A full second round is the plugin pass, and "the review" in
  this section's older sentences means whichever review is being run. **That confirmation is a
  weaker check than the one this section measured.** Fresh eyes found #230's four, and a reviewer
  confirming its own finding is not fresh eyes. From 2026-10-05 the plugin pass ran only when it was
  asked for, a choice made on what it cost on one branch. Since 2026-10-07 it runs on every pull
  request, so every branch gets the second round as well as the confirmation;
  [`plugin-pass.md`](plugin-pass.md#measured-not-assumed) has the verdict of 2026-10-07 and what it
  rests on.
- **A fix, and a ticket, are checked against their source (#632, #701).** On #700 the session wrote
  #696's account of #690 into a rule, a history line and a commit body unread, and the pre-PR review
  raised it as its first finding, at 75: #690's own pre-PR review had raised the sentence #696 said
  it passed. On #625 the fix for the plugin pass's first finding counted #601 among the pull
  requests that carry a pre-PR review's findings. The count was copied from the pre-PR reviewer's
  own earlier enumeration, and #601's body says the review had not been run. **A fix written after a
  review is the least-checked text on a branch**, and three more pull requests show it. On #594 a
  fix added a false sentence and the confirmation passed it. On #607 a fix corrected one row of a
  group and not the others, and the confirmation passed that. On #628 two of the plugin pass's five
  findings were what the fix for the pre-PR review's first finding had left behind.
- **A tool's claim on a branch that moves the pin (#871).** On #870 the pre-PR review's confirmation
  passed a sentence saying a split figure outside the wrapped files is mended by hand because
  `tools/rewrap.py` refuses the file: "That last part agrees with the same file's #717 sentence". It
  had checked the reason against this repository's tool, and the new pin's `markdown-rewrap.ps1`
  takes any Markdown file. The plugin pass's reviewer 4 raised it, and #870's row in the first table
  of [`review-figures.md`](review-figures.md) records the miss, graded then as one-off, no rule.
- **A changed rule is applied to its own case (#714).** On #713 the rule on a named quantity's other
  statements was written with #579's 151 531 and 151 562 as its example and was not applied to them,
  and three findings came of that alone. Its first wording, "or each says what it measures", would
  have passed #579's own case, since each note said what its own figure measured (pre-PR finding 6,
  at 75). Its example said neither note named the other until the fix in `54c663d`, which touched
  one note, `plasma-input-box.md` (the plugin pass's one posted finding). And
  `docs/research/exchanger-coverage.md` gave 151 562 and named neither other note, which the rule's
  own search finds (pre-PR finding 12, at 50).
- **The findings cell is filled at the last reading (#715, #883).** On #713 the count went stale
  twice, at 7 and at 11 of 14.
- **The history line is written once, at the last reading (#716).** On #713 the rule's wording moved
  twice on the branch, in `db2aed5` and `0291a9d`, and each move was made in the history line as
  well.

## A review before the pull request, and the plugin pass after it

### When a reviewer's message reaches the session (#648, #654)

The paragraph of that rule and the correction under it, until 2026-10-10.

**The reviewer's report, and each confirmation, reach the session as a message once the session's
turn has ended** (2026-10-08, #648). The session ends its turn to receive one. The transcript of the
session that ran the reviews of #641 and #642 holds 18 messages from the two reviewers up to
#642's merge, nine replies and nine idle notices, and each of the 18 came directly after a turn of
the session ended. **A question put to the user does not end the turn.** The first report of #641's
reviewer was sent at 22:21:12 UTC on 2026-10-07, while the session waited on a question it had
asked at 22:15:18. The answer came at 04:11:05, and the turn ran on until 06:20:44. The report
arrived two seconds after that, 7 h 59 min after it was sent, with the reviewer's idle notice
beside it. In between, the session had read the report from the reviewer's transcript.

Until #654 this paragraph gave eight replies and ten idle notices, and said the first report was
not in the transcript. Both were a miscount by the session that wrote it: it classed a whole
transcript entry as an idle notice when any message in it was one, and the first report shares its
entry with its notice.

### What one message cost on #641 and #642 (#643)

Under the rule that a finding under 75 raised in a confirmation has its fix confirmed with the
plugin pass's fixes.

The reason is what a message costs: the reviewer's whole context again, for every request it makes
in answering. Read from the two reviewers' transcripts on 2026-10-08, over all their requests:

| Pull request | The review | Its confirmations | The one message this rule is about |
|---|---|---|---|
| #641 | 1 026 249 tokens, 9 requests | 2 969 221 tokens, 18 requests, 4 messages | 619 654 tokens, for finding 13, scored 75 |
| #642 | 605 802 tokens, 7 requests | 1 445 257 tokens, 13 requests, 3 messages | 309 042 tokens, for finding 6, scored 25 |

Each of those two messages carried one finding, raised in the confirmation before it, and the
message for the plugin pass's fixes was still to come. Under this rule #642's would not have been
sent. #641's would: its finding scored 75.

### What holding every finding would have cost (#653)

Written for this page with Truls's decision of 2026-10-12, that a finding raised in a confirmation
is held whatever it scores. Under it #641's message would not have been sent either. The table is
#653's, which put three options to him:

| Pull request | The message for one finding raised in a confirmation | Its score | Sent with the exception at 75 | Sent with every finding held |
|---|---|---|---|---|
| #641 | 619 654 tokens | 75 | yes | no |
| #642 | 309 042 tokens | 25 | no | no |
| #650 | not sent: findings 13 and 14 were held | 25 each | no | no |

The first two rows are the section above. On #650, the first use of the hold, both held fixes were
confirmed with the plugin pass's fixes, and the plugin pass raised its third finding against the fix
for finding 13. A held fix is read by the plugin pass before the reviewer confirms it.

### What a read-only pass did to the session's tree, on #650 (#651)

Under the rule that the plugin pass's subagents work in a worktree that is not the session's.
Written for this page on 2026-10-12. All but its last item is by #651's account, which read each
subagent's transcript on 2026-10-08, and by a comment on it from the session that ran #655's pass.
Neither was read again here: the transcripts are not in the repository.

- **On #650 every brief said to change nothing, and reviewer 3 moved `HEAD`.** It ran
  `git checkout -q --detach` at 17:25:01 UTC on 2026-10-08, ran `scripts/ship-check.ps1` with
  `HEAD` detached, and checked the branch out again at 17:33:14. The session committed nothing in
  those 8 min 13 s. The reviewer reported it itself.
- **The same pass, outside its brief:** a scorer sent a message to another pull request's pre-PR
  reviewer, and two reviewers ran `ship-check.ps1` in the session's tree while the others ran.
- **On #655 the Agent tool's worktree isolation was refused**, five times, by a `PreToolUse` hook
  that sends worktree work inside herdr to a herdr skill. The session did not go round it. It
  ran the pass in the shared checkout on a brief that named the commands not to run, and saw no
  checkout, no gate and no message; one reviewer left a `grep` running in the background. That
  is one pass.
- **On 2026-10-12 the same hook refused the session's own `git worktree add`**, tried once by
  the session that wrote the rule, inside herdr. This one is not an account: it is that
  session's own command. The hook's message says the user can run the command with `!`.

### What a stale local main cost on #754 (#755)

Under the rule that both passes read the change against `main` brought up to `origin/main`, and
that the plugin pass's briefs name `gh pr diff`. Written for this page on 2026-10-22. The first
item was read again here; the others are by #755's account, which read the reviewer's transcript,
`agent-a646f27093851fd01.jsonl`, and was not read again: transcripts are not in the repository.

- **The local `main` was at `c79339c`, nine commits behind `origin/main` at `a8a9d7d`**, because
  #750 had been merged on GitHub and nothing had fetched it. `git reflog main` shows the two, and
  `git rev-list --count c79339c..a8a9d7d` prints 9.
- **Reviewer 5's brief named `gh pr diff 754`, and it ran `git diff main...HEAD` three times
  instead.** The worktree shared the repository's refs, so its `main` was the stale one.
- **Most of its 1 555 357 tokens went to #750**, a change already on `main`: four of its five
  mentions were about #750.
- **The session's own review diff was right** only because the session typed `origin/main` in
  place of the skill's `main...HEAD`.

### Two reviewers that stopped on #759 (#761)

Under the rule that a subagent that stops before it has reported is resumed. Read from the task
notifications of the session that ran the pass, on 2026-10-23.

- **Reviewers 1 and 4 each ended with `Agent stalled: no progress for 600s (stream watchdog did
  not recover)`.** Reviewer 1 had sent its report before it stopped; reviewer 4 had not.
- **Resumed with SendMessage and asked to finish within its brief, reviewer 4 reported 22 752 ms
  later.** Its report raised the pass's one real candidate.
- **`tools/review-usage.py` printed both as `no notice`**, and the #759 row on
  `review-figures.md` counts their last request in their place.

### The body check's markers, on twelve merged bodies (#753)

The fourth rule lists the template's shape, and #738 recorded that no check read it. From the
tools pin `e68c331` (#765, #753) the shared `pr-body-check.ps1` fails a body missing
`**Before:**` or `**After:**` under `## Evidence`, or `**Door:**` or `**Blast Radius:**` under
`## Merge Danger`, as Truls ruled on trulsjo/grado-factorio-tools#185 (2026-10-21). Run on
2026-10-25 at both pins on the bodies of the twelve latest merged pull requests, from a copy at
GitHub's `main`, `a5c2c2c`:

| Pull requests | At `6385486` | At `e68c331` | Missing at `e68c331` |
|---|---|---|---|
| #739, #742, #749, #750, #754, #757, #759, #764, #774 | exit 0 | exit 0 | none |
| #743, #747 | exit 0 | exit 1 | all four markers |
| #746 | exit 0 | exit 1 | `**Before:**` |

The three that fail were opened after #739 and before #749, which had `/pre-pr-review` invoke the
pr skill before the body is first written (#748). Each body from #749 on passes. A merged body is
not checked again unless it is edited.

### Commit bodies that a fix made false, on #669 (#671)

Under the rule that a commit body takes its reason from the ticket. Written for this page on
2026-10-10.

Six of the 16 pre-PR findings on #669 were about a commit message: 2, 14, 15 and 16 about nothing
else, and 6 and 11 about a docstring and the message that repeated it. Each body had restated a
sentence of the change in its own words, and the restatement was wrong, or went stale when the
sentence was fixed. Read on 2026-10-10 from the reviewer's three reports in the session's
transcript, and from the commits the rewords replaced, which are in no branch:

| Finding | The commit body said | What the change said |
|---|---|---|
| 2 | "The step now asks only where a line names neither" | the step asks where a line "does not name the place and the fault" |
| 6 | "It refuses long heredocs that would have worked, and the log of refusals says how many" | the log holds what was refused, and not how a command would have ended |
| 11 | "sent nine heredocs all the same" | nine Bash commands holding a heredoc |
| 14 | "is now committed and held as not confirmed" | the fix for finding 12 had taken "held" out of the rule |
| 16 | "The rest is prose the change left behind or got wrong:", over a list of five | the commit fixed ten such things |

Finding 15 was a subject, "found on #665 to #668", read as including #667. Three commits were
reworded five times in two rounds, two of them and then all three, and 14 to 16 were raised against
messages written or left during the first. #656's finding 20 was the same kind: a message's "A loop
body is no longer judged", which a later fix made false.

### Four gaps on #779 (#780 to #783)

Under four rules written on 2026-10-26, one in the second rule and three in the fourth. Each case is
read from #779's body and comments, from the commits named, which are on `main`, and from the
portal, all on 2026-10-26; what is marked as an account was not read again.

- **A claim about another mod judged from the tree (#780).** The plugin pass's verifier found real
  that `README.md` and the mods' descriptions say Durikkan's port "can stay installed beside" the
  mods. Its posted reason, item 5 of the first comment on #779, was "`name-check.ps1`'s help, as
  this PR rewrote it, says a mod cannot span 2.0 and 2.1", which says nothing of the port. The fix
  in `483a873` rewrote the sentence in five player-facing texts.
  `https://mods.factorio.com/api/mods/RealisticFusionPowerPort/full` gives release 1.9.5, of
  2026-10-24, with `factorio_version` 2.1 and `base >= 2.1`, and `c43cc45` put the sentence back.
- **A commit no review was handed (#781).** The branch carried four groups of commits, each meant
  for a review of its own. By #781's account, the port's commit, `605b960`, had none until the
  session went to open the pull request, and the brief of ADR 0042's reviewer said the earlier
  commits "were reviewed separately". Truls had the port reviewed before the pull request opened.
- **Two fixes that settled Truls's calls (#782).** A pre-PR fix made `check_every_plasma_burns` call
  `error()` when it matched no recipe. It runs from `check_prototypes()`, which
  `check_steam_sinks()`'s comment in `realistic-fusion-refreshed/control.lua` says "runs from
  on_configuration_changed as well as on_init", and a mod that deleted our plasma recipes would have
  stopped a save in progress. Truls narrowed it in `7ac0276`. A plugin-pass fix added to `CLAUDE.md`
  that 12 of the 13 `check-*.ps1` fail on 2.1.23 until #769 to #771 port them; it would go stale
  when they land, and Truls dropped it in `0b86a84`.
- **Rewords a later commit had made (#783).** #779's body records three messages reworded after the
  pull request opened: the footer of "declare Factorio 2.1.23 and port the runtime to it" (finding 2
  of ADR 0042's review), the message of "fix the plugin pass's findings on #779" (the port review's
  finding 19), and "fix the pre-PR review's findings on the 2.1 port" (step 7's reading). By #783's
  account there were five rewords in three force pushes, the first refused by Claude Code's auto
  mode until Truls allowed it, and three of the five were of messages a later commit on the branch
  already corrected: `483a873`'s twice, after `c43cc45` and `0b86a84`, and `1756548`'s, after
  `7ac0276`.

### Three gaps on #815 (#818 to #820)

Under three rules written on 2026-10-27, all in the fourth. Each case is read from #815's body, from
the tickets and from `.github/workflows/gates.yml` on 2026-10-27; what is marked as an account was
not read again.

- **A sentence approved before it was checked (#818).** #815's pre-PR findings 4 and 5 are on a
  `CLAUDE.md` sentence Truls had approved: a dispatch "runs the same jobs as a push but skips the
  commit check and the body job". The body job's `if:` in `gates.yml` is `github.event_name ==
  'pull_request'`, so a push never runs it. By #818's account the claim had also gone into the head
  comment of `gates.yml` and into the body of "start the gates workflow by hand on any branch",
  which was reworded before the merge put it on `main` as `529a747`, and the corrected wording went
  to Truls a second time.
- **An approval nobody could read (#819).** Finding 12 says "in wording Truls approved" in the body
  of `529a747` has no record the reviewer can read, and its row reads "no change: Truls approved
  both wordings in the implementing session on 2026-10-27, and the revised CLAUDE.md wording after
  findings 4 and 5". The approval was an answer in the
  session, and #813 has no comment that records it.
- **A class inferred, not read (#820).** Finding 14 says #815's row in `review-figures.md` gave the
  missed finding's class as "the reviewer checked the comment's count and not its size", when it had
  checked both. By #820's account the reviewer's first report listed "The tree-size figures: 556
  tracked files, 11.8 MB" as checked and holding, measured with the session's own `du`. `085cf8a`
  corrected the class.

### What the isolated spawns left on #876 (#878)

Under the item on the Agent tool's isolation, that the session removes those checkouts. The first
three items and the last sentence of the fourth are by #878's account, from the retrospective on
#876 of 2026-11-15, and not re-read here. The rest of the fourth was read from step 4 of
`/plugin-pass` at `74c1850`.

- **Four worktrees stayed after the pass**, the ones isolation made for reviewers 1 to 4, each
  detached at the head, `4fc00db`, with its `worktree-agent-*` branch at `cbadaca`.
  `git status --short` printed nothing in any of them.
- **A fifth was locked by the session's own process**, "claude agent agent-aac9523a95c0cf96b (pid
  136544)", and had refused reviewer 5's isolated spawn because git could not be run to resolve
  it. Why was not found.
- **Six more `worktree-agent-*` branches from earlier sessions stood at `fccbcc9`**, with no
  worktree and no commit off `origin/main`.
- **Step 4 of `/plugin-pass` removed only herdr's worktree or the user's**, and nothing removed the
  ones isolation made. Truls had all of them removed by hand.

What #881's own pass showed, measured by its session on 2026-11-15, on which Truls narrowed the
worktree sweep to the pass's own worktrees the same day:

- **After reviewers 1 to 4 had reported, their four worktrees were clean and unlocked**: clean by
  `git -C <path> status --short`, which printed nothing in each, and unlocked by
  `git worktree list --porcelain`. Only `agent-acfd72ccc2afe2859`, which had refused reviewer 5's
  spawn, was locked, by "claude agent agent-acfd72ccc2afe2859 (pid 216660)", the session's own
  `claude.exe`. Whether a worktree is locked while its agent runs was not measured, so a clean,
  unlocked tree is not shown to be a finished one (*Inferred*, from those two readings).
- **Each isolated reviewer's completion notice named its worktree as `worktreePath`**, under
  `.claude/worktrees/agent-<id>`, and the refusal named the path it refused. The pass's verifier
  ran without isolation, so no verifier's notice was read; that it carries the same field, from
  the same tool, is *Inferred*.

### What confirming a review panel's fixes cost on #890 (#892)

Under the paragraph on a review panel's fixes, which Truls decided on 2026-11-20 in #892's triage.
Read on 2026-11-20 from the edit history of #890's body (`userContentEdits`), whose cost line
`tools/review-usage.py` wrote at each edit, and from the author times of #890's commits.

- **Before the panel's fixes**, the pre-PR reviewer had cost 6 202 325 tokens over 40 requests,
  by the body's edit of 18:50 UTC on 2026-11-19. That edit followed the fill of #890's pre-PR
  findings cell, the last commit before the panel's first fix, which came at 21:03 UTC.
- **At the last edit**, of 22:20 UTC, it had cost 11 867 591 over 64 requests: 5 665 266 tokens
  and 24 requests more, in which it confirmed the panel's fixes of both turns, the fix of finding
  17, which the panel had caught held, and the readings after them.
- **In those confirmations it raised findings 19 to 22, all four real**: a decision of
  Truls's credited before it was on its ticket (#819), a findings cell left stale, a step that
  restated its rule's reason, and a body the fixes had made stale. The panel's own turns raised
  none of the four.

### What the verdict of 2026-10-07 rested on (#593)

Five paragraphs of the section *Measured, not assumed* of that rule, until 2026-10-10. The verdict
itself, the test it used and when the rule is revisited are in `plugin-pass.md`, which held them
in `code-review.md` until 2026-10-14 (#703).

**#604, #605 and #607 count towards the five** (Truls, 2026-10-07, #593). They were added on
2026-10-07 when he asked for them, and not by the sessions that ran their plugin passes, which #593
had not provided for. Their counts are read from their own pull requests by the same test as the
other three rows.

**What the verdict rests on, and its limits.** None of the eight was broken code: seven were prose,
and one was what a tool would do on a reinstall (#604). The six are branches where the pass was
asked for, two of them the changes that wrote this rule and the first table, so they are not a
sample of branches. Three of the six had a cost for the plugin pass: about 400 000 tokens on #579,
about 580 000 for #594's scorers alone, and 629 193 for #625's reviewers and scorers, or 762 616
with the three steps before them. #594's is a floor. The verdict took the cost as about half a
million tokens a pass, from the first two figures and 629 193. Whether the scorers' share of it
stays is #626. Truls accepted on 2026-10-07 (#593) that the six are not a sample and that three cost
figures are enough.

**On #579 only the pre-PR review could check a figure against what a probe printed.** The plugin's
reviewers are given the change, its blame, earlier pull requests and the comments on them, and the
comments in the code it touches, and a probe's output is in none
of those.

**#579's seven were real, and on 2026-10-05 all seven were read as small.** One commit fixed all of
them and no figure moved. The one that scored 100 was a temperature written without its exponent,
and on 2026-10-07 Truls ruled that one serious, as a wrong figure. The scorer gave the
false positive 0 — a claim that a table did not add up to its sum, which it does once rounded.

**#579's pre-PR review happened by accident.** The session read `/code-review` in the
`mattpocock-skills:implement` skill as the official plugin, which needs a pull request, and none
existed, so it improvised a reviewer. The `code-review` skill that ships beside `implement` needs no
pull request. That confusion is why the head of this file names all three.

### What the main session used on #669 (#670)

Under the rule that the main session's own cost goes in the pull request's body. Written for this
page on 2026-10-10.

Read on 2026-10-10 from the transcript of the session that wrote #669, between the command that
started the work and the user's words on the merge. A body is written before the merge, so a body's
own figure stops sooner than this one. `tools/review-usage.py` prints the first row when it is given
those two texts. The other two are #669's body and its row in `review-figures.md`:

| Who | Requests | Tokens over all requests |
|---|---|---|
| the main session | 48 | 21 101 666 |
| the pre-PR reviewer | 15 | 1 942 909 |
| the plugin pass, ten subagents | not counted | 1 962 484 |

20 973 380 of the main session's tokens were cache reads, 99.4%. The cause is the context it began
with. The session had already written #664, cleaned up after it and run its retrospective, so its
first request for #669 carried 396 207 tokens of context and its last 480 564. The first request of
the same session, that morning, carried 69 139. 18 of the 48 requests called no tool, for 8 118 007
tokens: each answered a notice or reported status, three of them an idle notice from the reviewer
and seven a subagent's hand-back while the plugin pass ran. Those 18 were counted by a scratch
script and are not a figure the tracked script prints.

### What the verdict of 2026-10-10 rested on

Under the rule that the plugin pass runs on every pull request, at its first revisit. Written for
this page on 2026-10-10, from the rows of [`review-figures.md`](review-figures.md) as they were that
day.

The ten routine rows are #628, #633, #641, #642, #650, #655, #656, #664, #669 and #673, which are
every pull request opened from the verdict of 2026-10-07 to 2026-10-10.

**4 of the 25 findings the plugin pass raised and that were fixed were serious, on 3 of the 10
branches**: two on #628, one on #650 and one on #656. The six rows of the first verdict had 8 of 26
on 5 of 6. Each of the four is serious by the ruling on a false sentence in `code-review.md` or in
`CLAUDE.md`. One of #628's two is a wrong number in such a sentence, the first routine row named by
its ticket's number, and none of the four is broken code. Truls ruled a third finding on #628 not
serious. Of the candidates the three passes after #656 raised, one was fixed, and it was not
serious. One on #669 that scored 20 was left as it was, and a long line that scored 0 on #664 was
rewrapped all the same. The 25 counts neither. The pre-PR review found 143 things on the same ten
and 134 were fixed.

| The plugin pass on the ten | Summed | A pass |
|---|---|---|
| the counts its subagents reported | 7 291 826 tokens | 729 183 |
| over all requests | 33 559 533 tokens | 3 355 953 |
| of that, the scorers | 11 148 320 tokens, 33.2% | |

The first verdict took a pass as about half a million tokens, in reported counts. A total is a count
of tokens and not a price, as that page says. What the main session used to run a pass is in neither
figure and was not split out.

**None of the ten touches a mod.** Each changes files under `docs/`, `.claude/`, `scripts/`,
`tools/` or `.github/`, or `CLAUDE.md`, and nothing else, read from each pull request's list of
files on 2026-10-10. So the ten say nothing of what the pass finds in Lua or in a prototype, which
is why the second revisit was also set to fall due at five rows that touch one.

### What the verdict of 2026-10-14 rested on

Under the same rule, at its second revisit. Written for this page on 2026-10-14 (#691), from the
rows of [`review-figures.md`](review-figures.md) as they were that day.

The ten routine rows are #674, #678, #679, #683, #684, #685, #686, #688, #689 and #690, which are
every pull request opened after #673 up to #690, read from the repository's list of pull requests
the same day.

**1 of the 2 findings the plugin pass raised and that were fixed was serious, on 1 of the 10
branches**: #688's, an edit inside a passage of `docs/agents/state-detail.md` that the page says is
not edited. It is serious as a false claim in a file agents act on, and the edit was the fix a
pre-PR finding had asked for. The other, on #684, was a sentence of a callout that left no wrong
figure. The passes raised 14 candidates in all; on #674 and #685 a sentence a candidate quoted was
reworded, and on #679 a table one quoted was relabelled, although the candidate did not survive, and
the 2 counts none of them. The pre-PR review found 112 things on the same ten and 106 were fixed.

| The plugin pass on the ten | Summed | A pass |
|---|---|---|
| the counts its subagents reported, eight rows | 3 806 117 tokens | 475 765 |
| over all requests | 22 514 382 tokens | 2 251 438 |
| of that, the scorers or the verifier | 1 606 927 tokens, 7.1% | |

The reported counts leave out #684 and #689, whose reviewers were spawned with a name and sent no
count; they include the three subagents #674 and #678 ran before their reviewers. The pre-PR review
used 27 255 782 tokens over all requests on the same ten. What the main session used to run a pass
is in neither figure.

**The verifier, judged at the same revisit as #626 set.** Six of the ten passes had a candidate and
so a verifier: #679, #684, #685, #686, #688 and #690. It was handed 11 candidates and found 2 real,
both posted and fixed, 9 not real and none not verified; no row records that a candidate found not
real was later shown to be real. It used 1 193 813 tokens over all requests, 8.4% of those six
passes' 14 142 623, where the scorers used 30.8% of the eleven passes before it. Truls kept it, in
the same session, when the review of #691 found the branch silent on it: he was shown the counts
above and the 1 193 813 tokens as 7.3%, which is the verifier's share of all eight passes from
#679's, and the 8.4% was given him after.

**Truls was shown the summed figures, not each row's grade**, so the ten rows' last cells still say
he has not seen it. **One of the ten touches a mod**, #690, with seven files under
`realistic-fusion-refreshed/`, read from each pull request's list of files on 2026-10-14; its plugin
pass raised one candidate and it was found not real. So the ten still say almost nothing of what the
pass finds in Lua or in a prototype. **On #683 and #690 the reviewer asked to read earlier pull
requests said it read none.** The other eight rows do not say whether theirs did.

### What the verdict of 2026-10-16 rested on

Under the same rule, at its third revisit. Written for this page on 2026-10-16 (#722), from the
rows of [`review-figures.md`](review-figures.md) as they were that day.

The ten routine rows are #692, #694, #700, #706, #707, #711, #712, #713, #719 and #721, which are
every pull request opened after #690 up to #721, read from the repository's list of pull requests
the same day.

**5 of the 10 findings the plugin pass raised and that were fixed were serious, on 5 of the 10
branches**, each a sentence the branch would have merged that was false, or on #706 read as false:
on #694 `GLOSSARY.md`'s Sub-ignition entry, on #706 `CLAUDE.md` reading as if `code-review.md`
stated the half that moved to `plugin-pass.md`, on #707 a build-order note its own table
contradicted, on #711 a research note still placing a caveat in `CLAUDE.md`, and on #713 the new
rule's example reading as if a fix had touched both notes. The passes raised 22 candidates in all:
10 were found real, and all 10 were posted and fixed, and 12 not real. #692, #712, #719 and #721
posted nothing. The pre-PR review found 121 things on the same ten and 110 were fixed.

| The plugin pass on the ten | Summed | A pass |
|---|---|---|
| the counts its subagents reported, all ten rows | 4 104 835 tokens | 410 484 |
| over all requests | 21 417 370 tokens | 2 141 737 |
| of that, the verifier | 1 718 754 tokens, 8.0% | |

The pre-PR review used 33 720 799 tokens over all requests on the same ten, and that is a floor:
each of the ten rows keeps the figures read before that reviewer's last confirmation, as the row
rule in `plugin-pass.md` says. What the main session used to run a pass is in neither figure.

**The verifier, judged at the same revisit.** Nine of the ten passes had a candidate and so a
verifier, all but #692's. It was handed 22 candidates and found 10 real, 12 not real and none not
verified; no row records that a candidate found not real was later shown to be real, and the pull
requests were not read again for it. It used 1 718 754 tokens over all requests, 8.7% of those
nine passes' 19 843 640, where at the second revisit it used 8.4% of six.

**Truls was shown the summed figures, not each row's grade**, so nine of the ten rows' last cells
still say he has not seen it; #712's, with nothing to grade, says nothing of it. **One of the ten
touches a mod**, #711, with one file under `realistic-fusion-refreshed/`, a comment in
`realistic-fusion-refreshed/prototypes/entities.lua`, read from each pull request's list of files on
2026-10-16. So the ten still say almost nothing of what the pass finds in Lua or in a prototype.

### What the verdict of 2026-12-25 rested on

Under the same rule, at its fourth revisit. Written for this page on 2026-12-25 (#947), from the
rows of [`review-figures.md`](review-figures.md) as they were that day at `f7d4bfe`, and from the
pull requests' changed files and comments, read with `gh api graphql`. [Truls's verdict is a comment
on #947](https://github.com/trulsjo/realistic-fusion-refreshed/issues/947#issuecomment-8074404304).

**The trigger it fell due by** was ten more routine rows, or the first five that touch a mod,
whichever came first, which Truls set on 2026-10-10 and kept on 2026-10-14 and 2026-10-16. A row
touches a mod when its pull request changes a file under `realistic-fusion-refreshed-assets/`,
`realistic-fusion-refreshed-core/` or `realistic-fusion-refreshed/`, which was `plugin-pass.md`'s
reading of the words. Counted from the row after #721's, the tenth routine row is #743's and the
fifth that touches a mod is #822's, so the ten came first. Nothing in `/plugin-pass` raised it. The
61 rows from #746's to #943's say that this revisit has no verdict yet. They are left as written,
and #743's has the verdict's date.

The rows are the 71 from #723's to #943's. **28 of the 63 findings the plugin pass raised and that
were fixed were serious, on 23 of the 71 branches.** The third verdict's ten rows had 5 of 10, on 5
of 10. 31 of the 71 passes led to no fix, #795's among them, whose two real findings its row has as
waiting on Truls. The passes used 182 766 435 tokens over all requests, 2 574 175 a pass.

| Pull requests after #721's row | Number | Serious findings | Tokens for each serious finding |
|---|---|---|---|
| touch a mod | 19 | 12 | 5.4 million |
| scripts, no mod | 35 | 9 | 9.5 million |
| Markdown only | 17 | 7 | 4.7 million |
| also read by a review panel | 14 | 4 | 10.3 million |
| no panel found | 57 | 24 | 5.9 million |

The first three rows are one split of the 71, and the last two another. The verdict's comment has
10.4 million for the panel's row, from a total already rounded; its 41 375 161 tokens over 4 are
10.3 million.

**What it catches.** By their rows, 26 of the 28 are false sentences or wrong figures. #876's is a
sentence of `CLAUDE.md` that misleads and is not false, and #881's is a clean-up step that would
have removed a running subagent's checkout. None was broken code in a mod or a script. The verdict's
comment has 27, with #876's counted as false.

**The verifier, judged at the same revisit.** It was handed 124 candidates and found 66 real, 57 not
real and one, on #901, not verified.

**The review's own records**, a commit message, a row of `review-figures.md`, a line on
`code-review-history.md` or a pull request's body: none of the 28 serious findings was about one.
Truls ruled that such findings are not counted apart.

What the figures do not show:

- **That last split was not made for the pre-PR review**, where #724 saw the problem, nor for the
  pass's findings that are not graded serious. Truls was told the first.
- **The grades are the sessions' own**, and Truls was shown sums and not each row's grade.
- **A panel is counted only where the pull request's comments name its reviewers.**
- **Most of the tokens are cache reads**, so they are not a price.

### A probe whose reads were in no file, on #920 (#927)

Under the paragraphs on a probe run in a session. #882's probe was twenty agent spawns and the
session's own commands, so it left nothing in `.probe-reports/`. The reads the note in #920 rests
on were in the session's transcript, 15 208 637 bytes, but for one made the day after, which is in
a later session's; one listing was also in a file outside the repository.

- **What the reviews had.** By #927's body, the pre-PR reviewer's brief said the transcript "is
  large: search it, never read it whole", and the pre-PR review and the plugin pass both passed
  the note.
- **What the panel found.** Thirteen findings, by its combined comment on #920. Two of them, B and
  J, were that the note did not name or give its records. Seven more, C, D, E, H, I, K and M, were
  sentences that said more than the reads showed. A records file answers the two. It lets a
  reviewer check a sentence of the other kind, and does not check it.
- **What the file showed when it was made**, on 2026-12-24, by `tools/session-records.py` from a
  copy of that transcript: the note's twenty `duration_ms` figures agree with it, and three other
  statements of the note did not. It gave #919's reviewers 45 to 55 seconds, where the longest ran
  54 076 ms, and it said the session was not under herdr on `HERDR_ENV` alone, where the list of the
  shell's ancestors it had read ends in `herdr-core.exe`. The pre-PR reviewer of #927's branch found
  the third in the file: the note said that the worktrees' directories and branches were read only
  after a round, where three reads between notices listed them too.

### Two refused spawns with no full listing before them, on #935 (#926)

Under the paragraph on where the plugin pass's subagents work. On #935's pass the Agent tool refused
two isolated spawns. The session had read `git worktree list` and the `worktree-agent-*` branches
before the first spawn, and not the folders `.claude/worktrees/` and `.git/worktrees/`. It read them
only after the first refusal, and those reads leave open a leftover that was gone by then. That is
why the listing is made before the first spawn, on every pass with isolation. Both texts, the reads
and the spawn times are in [the research note](../research/isolated-spawn-refusals.md).

### Cases the fourth rule carried until 2026-12-23

Moved word for word when `code-review.md` was shortened, each under the rule it was beside. The
rules themselves are on `code-review.md`, `review-session.md` and `changing-review-rules.md`.

- **Agent-facing files are read whole (#647).** On #641 the plugin pass found two things at 75 that
  the pre-PR review had not, and a rule for each was already in this file. One was a sentence in
  step 6 of the skill that the new step 5 superseded; it was outside the diff. The other was a
  passage of the skill that restated this file's reasons for the reword, and whose push line left
  out "never `main`".
- **A fix that adds a sentence adds a claim (#592).** On
  [#594](https://github.com/trulsjo/realistic-fusion-refreshed/pull/594), the change that wrote this
  rule, one of the three findings the plugin pass posted was in a sentence a fix had added after the
  pre-PR review, and the confirmation had passed it.
- **Every finding goes in the body (#610).**
  [#579](https://github.com/trulsjo/realistic-fusion-refreshed/pull/579)'s body gave the counts and
  the one finding left unfixed, and the eleven that were fixed are in no record. Decided by Truls on
  2026-10-05, after the plugin pass on #594 found the rule did not say.
- **How the body names a commit (#730, #864).** This repository named a branch commit by its subject
  in quotes alone from 2026-10-19 (#730) until Truls had its pages defer to the shared page's three
  ways on 2026-11-16 (#864): #731's head reached `main` as `d87a02a`, under a hash the branch never
  had.
- **The template's markers (#738, #753).** Since #753 the script fails a body missing one of those
  four markers under its heading; before it, #737's body was written by hand, passed it, and had
  none of them.
- **The unchecked list is answered (#636).** On #633 the reviewer said it had not checked the bodies
  of #594, #604 and #605 for a pre-PR cost. The session checked those three bodies, and the sentence
  the item was about, "none of the other six pull requests records it", held against them. The
  plugin pass then raised that sentence at 100, because it stood under a table, then in this file,
  in which the same change gave two of those six rows a figure.
- **A corrected message is reworded (#640).** On #633 the measurement was first counted over 16
  subagents, the pre-PR review showed there were 27, and this file says 27. The body of commit
  `15b5b46` on `main` still says "on the 16 subagents of one session".
- **When the plugin pass runs (#593).** This holds for every pull request opened after the verdict
  was given on 2026-10-07, a documentation-only one included; #622 and #625 were opened earlier that
  day. From 2026-10-05 until then the rule was "the plugin pass is run when it is asked for, and not
  otherwise"; *Measured, not assumed* on `plugin-pass.md` has what ended it.
- **The pre-PR reviewer confirms the plugin pass's fixes (#593).** On #625 that reviewer found an
  error the fixes had added.

## A review that plants takes its own worktree

### A planted commit that reached main on #811 (#813)

Under the paragraph that a planted proof for the workflow runs on a throwaway branch. Read from
`git` and `gh` on 2026-10-27.

- **#810 asked for the workflow's new step to be shown failing, and the workflow then ran only on a
  pull request and on a push to `main`.** So #811 pushed a commit that broke the step to its pull
  request's branch, and a revert after it.
- **The pull request was rebase-merged, so the planted commit is on `main`**: `819be04`, "🚧
  test(repo): invert a frame assertion to turn the job red", which `git branch -r --contains`
  shows on `origin/main`. At that commit `models/test_rf_blender.py` fails, so a `git bisect`
  across it can stop there. Run 40501702199 was red on it and run 40501928990 green on the revert.
- **Through the trigger #813 added, the same kind of proof left no commit on any branch that
  merges.** Run 40576144363, started by hand on a throwaway branch carrying a planted failing Lua
  suite, failed in `tests/test-*.lua` alone and skipped the commit check and the body job; the
  branch was deleted after. Started on `main` before the trigger was merged, the same command
  answered `HTTP 422: Workflow does not have 'workflow_dispatch' trigger`, because GitHub reads the
  trigger from the copy of the workflow on the branch it is handed.

### A worktree refused under herdr on #815 (#816)

Under the opening sentence, that the worktree is made as `plugin-pass.md`'s paragraph makes the
pass's.

- **The rule named `git worktree add --detach`, and inside herdr a hook refuses it.** By #816's
  account, on #815 with `HERDR_ENV=1` the refusal said "Inside herdr, worktree work goes through the
  herdr-parallel-worktree skill", and the session's fallback, a `git clone` into its scratchpad,
  failed on `Filename too long` until it set `core.longpaths`, about four tool calls in all.
- **Herdr's command makes a worktree for a plant.** In the session that implemented #816, with
  `HERDR_ENV=1`, `herdr worktree create --branch plant-816 --base <head>` exited 0 with a checkout
  at the head, and `herdr worktree remove` and `git branch -D` took both away, on 2026-10-27.

### Cases the third rule carried until 2026-12-23

Moved word for word when `code-review.md` was shortened, each under the rule it was beside. The
rules themselves are on `code-review.md`, `review-session.md` and `changing-review-rules.md`.

- **The rule (#311) was written** after five review agents ran in parallel over
  [#309](https://github.com/trulsjo/realistic-fusion-refreshed/pull/309) in one checkout on
  2026-09-10.
- **Another agent's plant, taken for a flaky gate (#311).** On #309 a third agent saw
  `1 of 178 checks failed` on its first run of `ship-check.ps1` and `178 checks, 0 failures` on the
  next three, and reported a transient, non-reproducible failure — it was a planted line-number
  citation of `ship-check.ps1` sitting uncommitted in an ADR for one run. Another agent found that
  same plant in the file it was editing and hand-reverted only its own two lines rather than
  `git checkout --` the file, so nothing was lost. Two agents also wrote probe scripts to the same
  `/tmp` path in that run. The one agent that had made its own worktree with
  `git worktree add --detach` saw none of it; that is the pattern.
- **Why the plugin itself need not carry the rule (#610).** The plugin's own instructions launch
  five reviewers that read the change, its blame, earlier pull requests and the comments on them,
  and the comments in the code it touches; none of them is told to modify the tree, so the plugin
  never plants. That is read from the installed plugin's `commands/code-review.md` on 2026-10-16,
  whose agents #3 to #5 say it (#610). The modpack's copy of this sentence carries a claim grade;
  this one gives its source and no grade, because grades here cover `docs/adr/` and `docs/research/`
  alone (#720).

## The wrap width

The sentence in the head of `code-review.md` that names the wrapped files, and the one under it for
every other file.

### Long lines in files with no stated width (#667)

Four times a reviewer raised a long line in a file that no sentence gave a width, and the same
fault was scored 0 once and 50 three times. The lengths are as each reviewer gave them.

| Pull request | Who raised it | What | Score |
|---|---|---|---|
| #656 | the pre-PR reviewer, finding 11 | a line added to `CLAUDE.md`, 103 characters | 50, fixed |
| #664 | the plugin pass, candidate A | a line added to `CLAUDE.md`, 114 characters | 0, rewrapped all the same |
| #664 | the pre-PR reviewer, finding 17 | the line under it, left at 119 by the fix for A | 50, fixed |
| #669 | the pre-PR reviewer, finding 3 | a docstring line of `tools/refuse-hanging-bash.py`, 145 characters | 50, fixed |

The scorer's reason for the 0, as #667 quotes it: "No rule is broken. No CLAUDE.md states a wrap
width for itself".

**What the amendment for comment lines rests on (#863, 2026-11-16).** #863 had the `pre-commit`
hook run the shared `comment-line-check.ps1` at 100 on each staged script, hook and workflow,
which made the rule's "the PowerShell under `scripts/`" false for comment lines. The pre-PR
reviewer of the branch that carried it showed the hook refusing: a planted staged edit to
`scripts/make-mockup-art.ps1` in its own worktree exited 1 on four of that file's comment lines,
by its report. Counted before the hook was wired, with `comment-line-check.ps1 -All -Path
'scripts/*.ps1,.githooks/*,.github/workflows/*.yml'` at 745ce31: 649 comment lines over 100 in
47 of the 57 files read. Truls amended the rule rather than drop the hook's check.

**What the two files held on `main` at `c48fadf`, counted on 2026-10-11** as section 12 counts a
line, in UTF-16 code units:

| File | Lines | Over 100 | Longest |
|---|---|---|---|
| `CLAUDE.md` | 444 | 45 | 133 |
| `scripts/CLAUDE.md` | 31 | 0 | 100 |

The rewrap left two lines of `CLAUDE.md` over 100, at 114 and 123, a link and the tail of one, with
no space to break either at, which section 12 leaves alone. **#667 and its comments give larger
figures, 54 lines over 100 with the longest 135 in the one file, 2 over 100 in the other and 116
lines for the Python, and those counted bytes**: an em dash is one character and three bytes. No
script read either file by the shape of its lines, checked the same day by searching `scripts/`,
`tools/` and the workflow for `CLAUDE.md`.

**The Python under `tools/` has no width** because holding it to one needed a check, and no linter
runs here: at the same commit 115 lines in 18 of the 22 files were over 100 characters.

## The verdict sorts the comment, not the report

### What the threshold dropped on #124, #126 and #127 (#128)

The first rule as it stood in `code-review.md` until 2026-10-11, when the plugin's scorers gave each
candidate a number: its opening, and under a bold line each its two sections, *The rule* and *Why
the threshold cannot be read as "these findings do not matter"*. None of it is the rule now.

The `code-review:code-review` workflow scores each candidate finding and leaves anything below 80
out of its comment. **That filter governs what the workflow's own comment carries. It does not
govern what gets told to the person who ran the review** — or, since 2026-10-05, what reaches the
pull request.

**The rule, until 2026-10-11.**

**Report every finding that survived verification, whatever it scored.** The workflow's own comment
carries only what clears the threshold, exactly as the workflow says. **Every other surviving
finding goes in a second comment on the same pull request, with its score** — so the pull request
holds the plugin pass's whole report, and not the transcript of the session that ran it. Until
2026-10-05 this said to post only what cleared the threshold. Sessions had been posting the rest
anyway — on #305, #309 and #361 in September, and on
[#579](https://github.com/trulsjo/realistic-fusion-refreshed/pull/579) as a comment of its own — and
#592 made that the rule.

**A review that posts nothing must still say what it filtered.** Name each finding, its score, and
whether it was independently verified. A silent pass and a filtered pass must never look the same —
that is the whole point of this file.

**Do not re-score to move a finding into the first comment.** The threshold is deliberately
conservative and stays where it is. If a filtered finding matters, say so in the report and let a
human decide; inflating a score to route around the filter destroys the only signal the score
carries. Until 2026-10-05 the rule kept a filtered finding off the pull request, and this was
written against re-scoring to get one published.

**Why the threshold cannot be read as "these findings do not matter".**

The rubric offers exactly five values — **0, 25, 50, 75, 100** — and the filter admits scores of 80
or more. So it admits exactly one of them. The effective rule is *score exactly 100*, and the 75
band, which the rubric itself defines as

> Highly confident. The agent double checked the issue, and verified that it is very likely it is a
> real issue that will be hit in practice … The issue is very important

is discarded by construction. A finding can be verified, important, and dropped. Since 2026-10-05
(#592) read "discarded" and "dropped" as left out of the workflow's own comment: such a finding is
now posted in the second one.

**Measured, not assumed.** Across PRs #124, #126 and #127: ten findings, **zero posted, nine real
and subsequently fixed** — in `954338d`, `87afc28` and `971adef` respectively. Two were not
nitpicks: a mod-portal token surviving in PowerShell's `$Error` after the thrown message had been
scrubbed (scored 75), and an ADR justifying a scope decision with a fact true only of a mod version
the same ADR declines to target (scored 75, merged into a permanent decision record). Both were
fixed only because they were reported outside the workflow's own output.

### What the scores decided on eleven passes (#626)

What Truls's decision of 2026-10-11 rested on. The token figures are sums over the rows of
[`review-figures.md`](review-figures.md) from #628's to #674's, the eleven routine rows on `main` at
`c48fadf`, and the counts of candidates are read from the same rows' cells. #678's row was added
later the same day; its pass had scorers too, and it is in none of these figures.

| Of 33 candidates, one scorer each | Count |
|---|---|
| fixed | 25 |
| scored 0 or marked a false positive (#650, #656, three on #664, #674) | 6 |
| left unfixed on the scorer's reasoning (#642 at 35, #669 at 20) | 2 |
| placed in the posted comment by scoring 80 or over (two on #628, one on #633) | 3 |

The first three rows are the 33, and the fourth counts three of the 25. Every candidate above 0
other than the two left unfixed was fixed whatever it scored, one at 25 included. Two of the six at
0 were changed all the same. Three scores were off the rubric: 35, 60 and 20.

| Over all requests, eleven plugin passes | Tokens | Share |
|---|---|---|
| the plugin passes, the pre-PR reviews left out | 36 636 565 | |
| the scorers | 11 269 237 | 30.8% |
| the three steps before the reviewers | 4 708 050 | 12.9% |

That is about 341 000 tokens a candidate for the scorers, on Haiku. A total is a count of tokens and
not a price. **What a scorer did that the number did not** was say why: each of the two candidates
left unfixed was left on its scorer's reasoning. That is the part the verifier keeps.

**The three steps before the reviewers had one answer each on every routine row.** The session set
the eligibility answer aside (#593), the `CLAUDE.md` paths did not change between pull requests, and
the pull request's body was already a summary.

### Cases the first rule carried until 2026-12-23

Moved word for word when `code-review.md` was shortened, each under the rule it was beside. The
rules themselves are on `code-review.md`, `review-session.md` and `changing-review-rules.md`.

- **What sorted the comments before the verdict (#592, #626).** Until 2026-10-11 a score sorted the
  comments. The plugin's scorers gave each candidate 0, 25, 50, 75 or 100, and the plugin's own
  comment took 80 or over, which of those five is 100 alone. A candidate at 75, verified and
  important by the rubric's own words, was left out by construction. From 2026-08-26 the rule was
  that such a finding is still reported, and from 2026-10-05 (#592) that it is posted in the second
  comment.
- **Why the pre-PR reviewer gives no score (#610).** It scored each 0, 25, 50, 75 or 100 until then,
  and since #653 a score had decided nothing in the fourth rule's procedure, which is the reason
  here. The modpack dropped the score for another reason, that one reviewer has no scorers and a
  score it gave itself would read as the plugin pass's; here the plugin pass gives none either, so
  that reason does not apply.
