---
name: plugin-pass
description: Run this repository's plugin pass on an open pull request. The session checks eligibility itself, five independent reviewers read the change, one verifier checks every candidate they raise against the tree, the mod portal or the game's API reference, and the result is two comments on the pull request and its two rows in docs/agents/review-figures.md. Use when a pull request has been opened.
---

# /plugin-pass

Runs **the plugin pass** that `docs/agents/code-review.md` defines under *A review before the pull
request, and the plugin pass after it*, and `docs/agents/plugin-pass.md`, which that section points
at, holds the pass's own half; `docs/agents/review-session.md` has what the session does with the
findings and the pull request's body. Those are the rule; this is the procedure. The pass is the
`code-review:code-review` plugin's, with the two departures `code-review.md` names (#626): the
session does the plugin's three opening steps itself, and one verifier takes the place of its
scorers. `/pre-pr-review` is the other pass and comes first; its reviewer is still running and step
7 needs it.

Every subagent here is read-only, and is told so. Each is spawned with the Agent tool as
`general-purpose`, never a fork, with a `description` that holds the pull request's number and the
word `tools/review-usage.py` sorts it by: `plugin pass #<n>: reviewer 2, shallow bug scan`,
`plugin pass #<n>: verifier, <how many> candidates`.

**None of them works in this session's checkout where a worktree can be had** (#651, #699; the rule
is in `docs/agents/plugin-pass.md`). Where `HERDR_ENV` is set, make the worktree at the end of step
1, from the repository's root, and spawn without isolation:

```
herdr worktree create --cwd "<repo root>" --branch plugin-pass-<n> --base <hash> --path "<repo root>/../rf-plugin-pass-<n>" --label plugin-pass-<n> --no-focus
git -C "<repo root>/../rf-plugin-pass-<n>" rev-parse HEAD
```

From herdr's JSON reply read `.result.worktree.path`, the directory, and
`.result.workspace.workspace_id`, the workspace to remove. The `rev-parse` must print `<hash>`
before step 2. After step 4 remove both:

```
herdr worktree remove --workspace <workspace id>
git branch -D plugin-pass-<n>
```

Elsewhere spawn each with `isolation: "worktree"`. Where herdr's command fails or a hook refuses
the isolated spawn, do not go round it, and make no worktree yourself: ask the user to make one
worktree for the pass, outside the repository, and to remove it after step 4:

```
! git worktree add --detach "<scratch>/plugin-pass-<n>" <hash>
! git worktree remove "<scratch>/plugin-pass-<n>"
```

`<where>` in the two briefs below is one of three, by which of those happened:

- **Isolation:** "Your own worktree is your working directory. Your first command there is
  `git checkout --detach <hash>`, the pull request's head, and `git rev-parse HEAD` then
  prints that hash. `<what it lacks>`"
- **herdr's or the user's worktree:** "Work only in `<that directory>`, which is at `<hash>`,
  the pull request's head: start every command there. `<what it lacks>`"
- **Nobody there to make one:** "Work in the repository's checkout, which is at `<hash>`, the
  pull request's head." The pull request's body then says the pass ran there.

`<what it lacks>` is "It has no submodule contents and no git-ignored file. Read one of those
from `<this session's checkout>` by its full path, and run no command there."

`<scratch>`, here and in the commands above, is the session's scratchpad directory, outside the
repository. `<files>` in the two briefs below is the subagent's own directory under it (#877):
`<scratch>/plugin-pass-<n>-files/reviewer-<k>/` for reviewer `<k>`, and
`<scratch>/plugin-pass-<n>-files/verifier/` for the verifier. It is in no worktree in any of the
three cases, the user's at `<scratch>/plugin-pass-<n>` included.

`<api>`, in both briefs, is this (#793): "A claim about a Factorio API class, method, parameter
or attribute is checked in the game's own reference, `runtime-api.json` and
`prototype-api.json` in the `doc-html` directory of the install, beside the `bin` that holds
the `Factorio.exe` `Resolve-FactorioExe` resolves, which is `$env:FACTORIO_EXE` where that is
set and `D:\SteamLibrary\steamapps\common\Factorio\bin\x64\Factorio.exe` where it is not. Read
the member there by name: a runtime class's under its `methods` or `attributes`, a
prototype's under its `properties`, inheritance through `parent`, and a concept, event, define
or prototype type under `concepts`, `events`, `defines` or `types`. The files are the
installed game's, so they hold the version the gates run against; `application_version` names
it. They are outside the repository, so a worktree does not lack them."

## Steps

1. **Do the opening steps yourself.** No subagent. Each line runs unchanged in Git Bash and in
   PowerShell.

   ```
   git fetch origin main
   gh pr view <n> --json state,isDraft,comments --jq ".state, .isDraft, (.comments[].body | .[0:15])"
   git ls-files "CLAUDE.md" "*/CLAUDE.md"
   gh pr view <n> --json body --jq .body
   gh pr view <n> --json headRefOid --jq .headRefOid
   git rev-parse HEAD
   ```

   The first brings `origin/main` up to date, and leaves the local `main` alone (#755, #758). Where
   it fails, stop and tell the user git's message: it fails with no network or no access to the
   remote. The second prints the state, whether it is a draft, and the first 15
   characters of each comment. Stop when the pull request is closed, is a draft, or has a comment that starts
   `### Code review`, and say which. Nothing else about the pull request stops the pass. The third line is the
   `CLAUDE.md` paths the reviewers are given, and the body is the summary of the change. The last
   two print the same hash, the `<hash>` of the briefs; if they differ, push or check out first.

   **Where the reviewers will be spawned with isolation, list what is there already** (#926),
   before the first spawn, and keep what it prints for step 4. These three also run unchanged in
   Git Bash and in PowerShell. The last names `.claude/worktrees` twice, in the session's directory
   and in the main checkout, which differ where the session runs in a linked worktree, and prints
   `absent` for a folder that does not exist:

   ```
   git worktree list --porcelain
   git branch --list "worktree-agent-*"
   python -c "import os, sys; [print(d, os.listdir(d) if os.path.isdir(d) else 'absent') for d in sys.argv[1:]]" .claude/worktrees "$(git rev-parse --git-common-dir)/../.claude/worktrees" "$(git rev-parse --git-common-dir)/worktrees"
   ```

   Done when the six have been read, and that listing printed where the pass uses isolation.

2. **Spawn the five reviewers in one message**, on Sonnet (`model: sonnet`). Each brief is the
   block below with one task from the list under it, and nothing about what the author thinks is
   right:

   > You are one of five independent reviewers of pull request `<n>` of this repository
   > (`gh pr diff <n>`). Read the change with `gh pr diff <n>`, never with a local `git diff`
   > against `main`. `<your task>` The tracked `CLAUDE.md` files
   > are `<paths>`. In this repository a false sentence or a wrong figure in tracked prose is a
   > bug: `docs/agents/code-review.md`, *Review the prose, not only the code*, and the shared
   > `vendor/grado-factorio-tools/docs/code-review-rules.md`, *Prose*, say what to check.
   > `<api>`
   >
   > `<where>` You are read-only: edit and commit nothing. Run no `git checkout` but one named
   > above, and no `git switch`, `stash`, `reset` or `worktree`. Run no gate, leave nothing
   > running in the background, and send no message to another agent. Scratch files go in
   > `<files>`.
   >
   > Return a list of issues. For each: the file, the quoted words or code, what is wrong, the one
   > source that shows it, and why it was flagged. Leave out a pre-existing issue, a nitpick, and
   > what a linter or a gate would catch. A sentence that this change made false and did not touch
   > is not pre-existing: raise it. Line width is held in the files `docs/agents/code-review.md`
   > names as wrapped, and in a script's, hook's or workflow's comment lines and a tool's `#`
   > lines by the `pre-commit` hook; say nothing of a long line anywhere else, nor of one the hook
   > holds. List separately what you noticed and decided not to raise. Say so plainly if you
   > found nothing. Keep the reply under 400 words.

   The five tasks, as the plugin words them, one misspelling corrected:

   1. Audit the changes to make sure they comply with the CLAUDE.md. Note that CLAUDE.md is
      guidance for Claude as it writes code, so not all instructions will be applicable during
      code review.
   2. Read the file changes in the pull request, then do a shallow scan for obvious bugs. Avoid
      reading extra context beyond the changes, focusing just on the changes themselves. Focus on
      large bugs, and avoid small issues and nitpicks. Ignore likely false positives.
   3. Read the git blame and history of the code modified, to identify any bugs in light of that
      historical context
   4. Read previous pull requests that touched these files, and check for any comments on those
      pull requests that may also apply to the current pull request.
   5. Read code comments in the modified files, and make sure the changes in the pull request
      comply with any guidance in the comments.

   Each report arrives as a message once this session's turn has ended, as the pre-PR reviewer's
   does. A reviewer that stops before it has reported is resumed, as `docs/agents/plugin-pass.md`
   says (#761): send it a message with SendMessage, to its agent id, asking it to finish within
   its brief and send its report. One that reported and then stopped is left as it is. Done when
   all five have reported.

3. **Merge the candidates.** A candidate is an issue a reviewer raised; what a reviewer listed as
   noticed and not raised is a mention and goes to no verifier. Two reviewers raising the same
   fault is one candidate. Letter them A, B, C.

   **No candidate, no verifier**: do what step 4 does after its done-when, then go to step 5.

4. **Spawn one verifier for all of them**, on Sonnet. Its brief:

   > You are the verifier of the candidates five reviewers raised on pull request `<n>` of this
   > repository. For each candidate below you are given the quoted
   > words or code and the one source to check them against. Check that source, and nothing
   > else unless it sends you on. Where you need the change, read it with `gh pr diff <n>`,
   > never with a local `git diff` against `main`. `<api>`
   >
   > `<for each: its letter, the file, the quoted words, what the reviewer says is wrong, the
   > source>`
   >
   > `<where>` You are read-only: edit and commit nothing. Run no `git checkout` but one named
   > above, and no `git switch`, `stash`, `reset` or `worktree`. Run no gate, leave nothing
   > running in the background, and ask no other agent: send no message. Scratch files go in
   > `<files>`.
   >
   > A candidate about another mod's versions, dependencies or releases is checked against its
   > portal entry, `https://mods.factorio.com/api/mods/<name>/full`, and its line names the
   > release you read (#780).
   >
   > Return one line for each candidate: its letter, a verdict, and the evidence in a sentence.
   > The verdict is **real** when the source shows the fault, **not real** when the source shows
   > there is none or the fault is not this pull request's, and **not verified** when you could
   > not check it from the tree, from the portal for a claim about another mod, or from the
   > game's reference for a claim about its API. Give no score.

   A verifier that stops before it has reported is resumed as a reviewer is in step 2. Done when
   every candidate has a verdict. Then remove the worktree, or have it removed, if one
   was made, and read
   `git reflog -20`: the pull request's body says whether it shows a checkout since step 2.

   **Then remove what this pass's isolated spawns left** (#878), in the session's checkout. Its
   worktrees are the one each isolated spawn's completion notice names as its `worktreePath`, and
   one that a refusal of this pass's isolated spawn names. Each line runs
   unchanged in Git Bash and in PowerShell but the last, which is PowerShell's:

   ```
   git worktree list --porcelain               # each .claude/worktrees/agent-* path, and its lock
   git -C "<path>" status --short              # prints nothing: the worktree is clean
   git worktree unlock "<path>"                # only where the lock names this session
   git worktree remove "<path>"
   git branch --list "worktree-agent-*" --format="%(refname:short)"
   git rev-list --count origin/main..<branch>  # 0: it holds no commit off origin/main
   git branch -d <branch>
   $p = $PID; while ($p) { $q = Get-CimInstance Win32_Process -Filter "ProcessId=$p"; if (-not $q) { break }; "$p $($q.Name)"; $p = $q.ParentProcessId }
   ```

   Each of this pass's worktrees whose `status` prints nothing is removed, never with `--force`. A
   locked one is unlocked first where the lock names this session: its reason ends `(pid <p>)`,
   and `<p>` is the first `claude.exe` the last line prints, which lists the shell and then its
   ancestors, nearest first. Every other `.claude/worktrees/agent-*` worktree is left, clean or not (Truls,
   2026-11-15, in #881). Then every `worktree-agent-*` branch whose count is `0` is deleted with
   `-d`, never `-D`, earlier sessions' included; one checked out in a worktree left above is
   refused by git and left with it. A worktree of the pass's with changes, a lock that names any
   other process, every other `.claude/worktrees/agent-*` worktree, a branch with a commit off
   `origin/main`, and a branch `-d` refuses are left, and the pull request's body names each one
   left and why.

   **Where an isolated spawn of this pass was refused, by the Agent tool or by a hook, post a
   comment on #882** (#926) with `gh issue comment 882 --body-file`. With none refused, post
   nothing. The first line below prints one line for each pass with a comment of this form there so
   far, #935's included, so the count of its lines before this comment is posted is this pass's
   number. It takes a comment only where it opens with the heading, below one quoted line at most, so
   a heading further down in any comment, or a second comment for the same pass, adds nothing. Where
   #935's line is not printed, the read failed: run it again. The second gets the spawns' times from
   the session's
   transcript, `<session id>.jsonl`, which is beside the `<session id>` directory that holds step 6's
   `subagents`. Both run unchanged in Git Bash and in PowerShell 7:

   ```
   gh issue view 882 --json comments --jq '[.comments[].body | scan("^(?:>.*[\r\n]+)?### (Refused isolated spawns: the plugin pass on #[0-9]+)") | .[0]] | unique | .[]'
   python tools/session-records.py "<transcript>" isolated-spawns-<n> "--text=plugin pass #<n>: "
   ```

   The file the second writes has each spawn's call time, its result's time and a refusal's text. It
   takes in every call that holds those words, a spawn without isolation among them, so the ones for
   the comment's table are the calls of `Agent` that hold the line `isolation: worktree`. The comment
   is:

   ```
   ### Refused isolated spawns: the plugin pass on #<n>, <date>

   Pass number <the count> with a refusal after #935's. Claude Code <version>.

   | Spawn | Called (UTC) | Returned after | Refused |
   |---|---|---|---|
   | <each isolated spawn, a retry included> | <time> | <seconds> | <yes or no> |

   <each refusal's text, whole, in a fenced block>

   Before the first spawn: <what step 1's three lines printed, in a fenced block>

   Records: `.probe-reports/isolated-spawns-<n>.txt`, on one machine and in no commit.
   ```

   Where the number is 3, tell the user that #882's question is due.

5. **Check eligibility again** with step 1's second line, and **post two comments** with
   `gh pr comment <n> --body-file`. The first:

   ```
   ### Code review

   Found <k> issues:

   1. <the fault, in a line> (<real | not verified>: <the verifier's evidence>)

      <link to the file and lines, with the full commit hash>
   ```

   It lists every candidate found real or not verified, each said to be which. With none it says
   `No issues found. Checked for bugs and CLAUDE.md compliance.` The second comment, under
   `### What the plugin pass raised and did not post`, lists each candidate found not real with
   the verifier's reason, and each mention. It is posted when either list has an entry, and it
   says which reviewers raised nothing. A verdict is posted as the verifier gave it: where you
   read the source differently, say so beside it.

6. **Add the pull request's row to each table of `docs/agents/review-figures.md`, in one
   commit.** `python tools/review-usage.py "<subagents directory>" "#<n>" "<reviewer's name>"`
   prints the figures; step 6 of `/pre-pr-review` says where the directory is. The cells for the
   three steps say the session did them, and the scorers' cells hold the verifier's figures and
   say so. The pre-PR review's findings cell is written `open: filled after the last
   confirmation`, and step 7 of `/pre-pr-review` fills it (#883). `docs/agents/plugin-pass.md`
   has what a row holds and how it is graded.

   **Then count whether the rule's next revisit is due** (#947). `docs/agents/plugin-pass.md`, in the
   paragraph that opens "The rule is next revisited at", has how many rows it takes and the pull
   request they are counted after, `<last>` here. The first line prints how many pull requests
   after `<last>` have a row. The second lists the tickets, open or closed, among the newest 500
   whose title holds "revisit". Each runs unchanged in Git Bash and in PowerShell:

   ```
   python -c "import re; print(len({n for n in re.findall('(?m)^[|] #([0-9]+)', open('docs/agents/review-figures.md', encoding='utf-8').read()) if int(n) > <last>}))"
   gh issue list --state all --limit 500 --json number,state,title --jq '.[] | select(.title | test("revisit"; "i")) | [.number, .state, .title] | @tsv'
   ```

   Fewer than that many rows: nothing more. That many or more: run the second line, right before
   filing. A ticket for this revisit is one whose title holds `#<last>`: the ticket that held the
   last verdict names that row in its text, and is not one. Where there is one, in either state,
   file none. Where there is none, file one labelled `enhancement`
   and `ready-for-human`, as `docs/agents/issue-tracker.md` says, titled
   `Decide the plugin pass's next revisit: <count> rows since #<last>'s`. Its body says that the
   revisit is due, at which row, and what it decides, from *What the next revisit decides* on that
   page. Name the ticket in the report to Truls.

7. **Fix, and have the pre-PR reviewer confirm.** `docs/agents/review-session.md` says, under
   *Fixing* and *Confirming the fixes*, what becomes of a candidate found real or not verified, who
   confirms the fixes and from which diff, and that the class of a finding the pre-PR review missed
   is named in the pull request from the pre-PR reviewer's report (#820). A fix held under #643 and
   #653 is in that diff. The same page names the fixes put to Truls before they are written (#782),
   and the diff's commits are recorded as step 4 of `/pre-pr-review` says (#781). Before a fix is
   written, *Review the prose, not only the code* in `docs/agents/code-review.md` says what the
   session reads of its source (#632), before a fix that changes what a rule allows is sent, what it
   reads again of that rule (#788), and what a sentence in a fix, its commit message, the pull
   request's body or a reply saying a case cannot be tested names (#914).

   **Each edit of the body is checked before it is sent** (#730), as step 6 of `/pre-pr-review`
   sends one, with the `ship-check` log's pass line and the pull request's head where the body
   quotes one (#884), and with each gate run it quotes named with the commit it was made on, and
   with the revert where one was planted, since the run on the last head comes only after the cell
   is filled (#933): the edit
   that adds step 4's line on the reflog, and each edit for this step's fixes. The body names a commit of the branch as the shared
   `pr-body-convention.md`'s *Naming a branch commit* says, never by its hash, and its review sections stay below `## Summary`, `## Evidence` and `## Merge Danger`.

Then run step 7 of `/pre-pr-review`, the reading after the last fix commit.
