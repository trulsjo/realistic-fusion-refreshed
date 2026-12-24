# Isolated spawns: twenty asked for, none refused

Measured 2026-12-07 ([#882](https://github.com/trulsjo/realistic-fusion-refreshed/issues/882)) on
**Claude Code 2.1.337** with git 2.56.1.windows.1, Windows 11, in a session with `HERDR_ENV` unset,
though `herdr-core.exe` was the last of the ancestors its shell listed. **A claim here was measured by this session, or read from the record it names (a review-figures row, the ticket, a page under `docs/agents/`); one marked *Inferred* is concluded from the claims it names.** What the session measured, and one read a later session made, is in three records files copied from the two transcripts, which are on one machine and in no commit; *The records, and what cannot be read again* names them, and quotes the reads. Nothing in `/plugin-pass` or
`docs/agents/plugin-pass.md` changes with this note.

## The question

The plugin pass spawns five reviewers with `isolation: "worktree"`. By the passes' rows in
`docs/agents/review-figures.md`, on most passes since #870 one or more of those spawns was refused,
and the refused place has moved: the fifth on #876, #881, #887 and #889, the second, fourth and
fifth on #870, the first and fifth on #916, the third on #901. By the same rows, other passes
spawned five in one message and had none refused: #890, #894, #906 and #911. #882's body holds
the refusal on #881's pass, "its git identity could not be verified", and the lock line that
followed it; its comment on #901's pass holds that pass's. The question here is whether the count of spawns in one message, or
their arrangement over messages, makes the tool refuse.

## Method

Each spawn was a read-only agent on the Haiku model, asked only to report `git rev-parse HEAD` and
its working directory. Four rounds of five:

- **1a and 1b**: five spawns in one message.
- **2a and 2b**: three spawns in one message, then two in the next, sent before any of the three
  had finished.

Before the first round `git worktree list` held only the main checkout and no `worktree-agent-*`
branch existed. The session's `claude.exe` was pid 697504, by the shell's chain of parent
processes: `pwsh` 233488, `cmd` 381708, `claude.exe` 697504, and above it `pwsh` 285052 and
`herdr-core.exe` 24584. After each round, once every agent's
completion notice had arrived, `git worktree list --porcelain`, `.claude/worktrees/` and
`git branch --list "worktree-agent-*"` were read from the main checkout, and `.git/worktrees/`
after 1a, 1b and 2a but not 2b; 1b's and 2a's reads were made just before the next round. In
rounds 1b, 2a and 2b `git worktree list --porcelain` was also read from the main checkout between
notices, and no command was run inside a worktree. What round 1a ran between notices is under
Results.

## The records, and what cannot be read again

**This probe is not a `scripts/probe-*.ps1`, so it left no report of its own.** It was run
by hand with the Agent tool, and its records are files copied word for word, two of them from the transcript
of the session that ran it, `8588ff55-0b50-4b45-b093-97493c4cdabc`, on 2026-12-24 with
`tools/session-records.py`
([#927](https://github.com/trulsjo/realistic-fusion-refreshed/issues/927)). **They are in the
git-ignored `.probe-reports/` of the main checkout on the machine the probe ran on, and in no
commit**, so they cannot be read from anywhere else:

- **`.probe-reports/isolated-spawns-882.txt`**, the calls and notices from 16:18:46 to 16:58:28
  UTC: the twenty spawns, each agent's report, each completion notice with its `duration_ms`, and
  the probe's reads and cleanup quoted below with what each printed, each with its time.
- **`.probe-reports/isolated-spawns-882-passes.txt`**, the calls and notices after that which hold
  one of four texts: `plugin pass #918`, `plugin pass #919`, `worktree list --porcelain` and
  `git worktree remove`. It has the two real passes' spawns, their notices and the removals.
- **`.probe-reports/isolated-spawns-882-reflog.txt`**, one call of 2026-12-08, from the transcript
  of a later session, `361ee19b-4999-4b7b-a222-54f94b856d36`: the read of
  `git reflog show main` under Results.

Each file's head gives the selection it was made with. The shell's chain of parent processes, the
Claude Code and git versions and `HERDR_ENV` are in the first. Round 1a's first listing was also written to
`C:/src/factorio/_probe-882-1a.txt`, outside the repository.

**The session's checkout** was the branch `probe-isolated-spawns-882`, made at 16:18:53 UTC at
#919's commit "✨ feat(repo): warn when a run's game is not the mods' floor", as it stood then,
three commits beyond `6baf81b`; #919 was rebased afterwards, so that copy is on no branch now. The
branch's next commit was at 16:58:27, after the last round, so every spawn was made from that
commit. Its tree is not needed to check the agents' reported starting commit: each reported
`6baf81b`, which `origin/main` reaches, and that is what shows the worktrees did not start from
the checkout. Whether the checkout bears on a spawn being refused, this probe does not say: what
the tool reads from it while setting up isolation was not read, and #901's refusal named the
protected checkout.

**Each of the twenty spawns** asked for a background agent on the Haiku model with
`isolation: "worktree"`, named `Isolated spawn probe <round>-<n>`, with this prompt, the same for
all:

```
You are one of several agents in a probe of the Agent tool's worktree isolation. Do only this, read-only: run `git rev-parse HEAD` and `pwd` (or `Get-Location`) in your working directory, and report both lines verbatim, nothing else. Change no file, make no commit, run nothing else, install or download nothing.
```

**Each completion notice's `duration_ms`**, the source of the run times under *What it suggests*:

| Round | Agent `<n>`: id, `duration_ms` |
|---|---|
| 1a | 1: `ab667292f761216fb`, 18 673; 2: `a4cf77a848ae7f660`, 18 056; 3: `a861e8bdf8a7dd552`, 18 209; 4: `a41f4948d27c2ea63`, 16 988; 5: `a0d3e640e88d31041`, 17 018 |
| 1b | 1: `a813e74e01c04c35d`, 15 251; 2: `a90ade9cc73b0cecd`, 15 173; 3: `ae0f0a29c99201afb`, 18 407; 4: `acf3e14f7f62d8af0`, 19 880; 5: `a152f2f705ca587e7`, 16 734 |
| 2a | 1: `ac066ccff07042859`, 18 413; 2: `af86f63a1f7740c49`, 20 466; 3: `adc417e0f4ffd51d9`, 17 951; 4: `a48c51bba34c7a937`, 30 247; 5: `a359dc8ea4e36d65e`, 18 171 |
| 2b | 1: `a26117ee38ed2bbd8`, 17 869; 2: `aab38fa2bffde8801`, 17 822; 3: `ad90d1bbf57addcae`, 15 956; 4: `aad832d9a9d5ae65c`, 20 299; 5: `ad2f9fc6950a44a4a`, 21 196 |

From 15 173 to 30 247 ms. In 2a and 2b, agents 1 to 3 were the first message and 4 and 5 the
second.

What can be run again is the probe itself, by its steps under Method; what cannot is this run. The
reads, as printed, each from the main checkout:

- **Round 1a, before any agent had reported**, `git worktree list --porcelain`: the main checkout,
  then five `.claude/worktrees/agent-<id>` entries, each at `HEAD 6baf81b…` on its
  `worktree-agent-<id>` branch with a `locked claude agent agent-<id> (pid 697504)` line. One is
  quoted under Results.
- **Round 1a, after every agent had reported, as the completion notices arrived**, one before
  this read began and the other four while it ran,
  `git worktree list --porcelain | grep -E "^worktree|^locked"`: the main checkout and two
  entries, `agent-a0d3e640e88d31041` and `agent-ab667292f761216fb`, the agents whose notices came
  last, and no `locked` line. Seven seconds later `git worktree list --porcelain` listed the main
  checkout alone, while `ls .claude/worktrees` showed both directories and
  `git branch --list "worktree-agent-*"` both branches. At 16:20:08 UTC, eleven seconds before the
  cleanup, `ls .git/worktrees/` printed nothing.
- **Round 1b, after every agent had reported, before three of the five completion notices**, the
  same `grep`, then in the same command `ls -A .claude/worktrees`, `ls .git/worktrees` and
  `git branch --list "worktree-agent-*"`: the main checkout and three entries, no `locked` line, and
  the three agents' directories, metadata and branches. **Before round 2a**: the
  main checkout alone, `.claude/worktrees/` and `.git/worktrees/` empty, no `worktree-agent-*`
  branch.
- **Round 2a, after every agent had reported, before the last completion notice**, the same
  `grep` and the same three listings: the main checkout and one entry, the last agent's, no
  `locked` line, and that agent's directory, metadata and branch. **Before
  round 2b**: the main checkout alone, `.claude/worktrees/` and `.git/worktrees/` empty, no
  `worktree-agent-*` branch.
- **Round 2b, after both of the second message's agents had reported and before their completion
  notices**, the same `grep` and the same listings but that of `.git/worktrees`: the main checkout
  and those two entries, no `locked` line, and the two agents' directories and branches.
  **After the last notice**: the main checkout alone, `.claude/worktrees/` empty, no
  `worktree-agent-*` branch; `.git/worktrees/` was not read.

The cleanup's commands, run from the main checkout after round 1a, as printed:

```
for d in .claude/worktrees/agent-a0d3e640e88d31041 .claude/worktrees/agent-ab667292f761216fb; do [ "$(find "$d" -mindepth 1 | wc -l)" = 1 ] && rm -r "$d" && echo "removed $d"; done
git branch -d worktree-agent-a0d3e640e88d31041 worktree-agent-ab667292f761216fb
ls -A .claude/worktrees
git worktree prune -v
```

```
removed .claude/worktrees/agent-a0d3e640e88d31041
removed .claude/worktrees/agent-ab667292f761216fb
Deleted branch worktree-agent-a0d3e640e88d31041 (was 6baf81b).
Deleted branch worktree-agent-ab667292f761216fb (was 6baf81b).
```

## Results

| Round | Arrangement | Spawned | Refused | Left after the round |
|---|---|---|---|---|
| 1a | five in one message | 5 | 0 | 2 directories, 2 branches |
| 1b | five in one message | 5 | 0 | nothing |
| 2a | three, then two | 5 | 0 | nothing |
| 2b | three, then two | 5 | 0 | nothing |

**No spawn of the twenty was refused**, so there is no refusal text to record from this probe.
Every agent reported `6baf81bb8ea59f8f39618eec3cae614f0f1bc022`, and not the head of the branch the
session was on, three commits beyond it. That commit was both `origin/main` and the local `main`:
`git reflog show main`, read on 2026-12-08, has the local `main` at it from 2026-11-23 and no later
entry, so which of the two the tool starts from cannot be told from this run. Each reported its own directory,
`.claude/worktrees/agent-<id>`.

**Before any agent had reported, each worktree was locked by the session's own `claude.exe`.** That
was read once, in round 1a, and one of its five entries was:

```
worktree C:/src/factorio/realistic-fusion-refreshed/.claude/worktrees/agent-a0d3e640e88d31041
HEAD 6baf81bb8ea59f8f39618eec3cae614f0f1bc022
branch refs/heads/worktree-agent-a0d3e640e88d31041
locked claude agent agent-a0d3e640e88d31041 (pid 697504)
```

The other four were the same but for the id. That is the shape of the lock lines #881's and #901's
passes left on refused worktrees, as #882's body and its comment on #901's pass quote them, with
the session's own pid.

**After its agent had reported, a worktree still listed carried no lock line.** Every other read
that listed a probe worktree came after that worktree's agent had reported: in round 1a as the
completion notices arrived, and in 1b, 2a and 2b before the notices of the agents it listed.
Each read printed `git worktree list --porcelain` through `grep -E "^worktree|^locked"`, so a lock
line would have shown, and none did. When between the two reads each lock was lifted was not
read.

**In rounds 1b, 2a and 2b, nothing of a probe agent's worktree, clean and never checked out, was
found once the round was over.** The session removed none of it, and ran nothing that could;
*Inferred* from that, and not read: the harness took it down. What was read, and when:

- **Between notices, one `git worktree list` read a round**, after the agents of every worktree it
  listed had reported. The entries of agents whose completion notice had come were gone; those of
  agents that had reported and sent no notice yet were still listed, with no lock line. When each
  entry went, against its own agent's notice, was not read.
- **The directories under `.claude/worktrees/` and the `worktree-agent-*` branches** were read
  with that same read between notices, and were those of the entries it listed: three of each in
  1b, one in 2a and two in 2b. They were read again after the round: after 1b and 2a just before
  the next round, after 2b once its last notice
  had come. None was found. **`.git/worktrees/`** was read
  between notices in 1b and 2a, with an entry for each worktree listed, and after both rounds,
  when it was empty. It was not read in 2b.

**Round 1a differs.** Its read as the notices arrived listed two entries, and a read seven seconds
later none; but the two worktrees the session ran `git status` in kept their directory and their
branch, which the session removed afterwards. The next paragraph and Cleanup have them.

A reviewer's worktree on a real pass was not taken down; see the section on the two passes below.

**Round 1a left two half-removed worktrees.** After the agents' reports, as their completion
notices arrived, the session ran `git -C <worktree> status --short` in each worktree `git worktree list`
still listed, which were two of the five, and then an `ls` loop that matched none.
Those two, `agent-a0d3e640e88d31041` and `agent-ab667292f761216fb`, were then left as a directory
holding only a `.git` file, `gitdir: ../../../.git/worktrees/agent-<id>`, which named an entry that
no longer existed. Their branches were also left, with no commit beyond `origin/main`. `git worktree
list` no longer listed them, so no lock line was left either. In 1b, 2a and 2b the session ran no
command inside a worktree, and nothing was left behind.

## Cleanup

As `/plugin-pass` step 4 does, and only for the probe's own:

- **The two directories from 1a**: each held only the `.git` file, with nothing to lose, and was
  removed with `rm -r`. `git worktree remove` was not tried, since `git worktree list` no longer
  listed them. They were removed at 16:20:19 UTC, five seconds before round 1b's first spawn, so
  no later spawn ran beside a directory holding only a `.git` file, and none of the fifteen bears
  on the third suggestion below.
- **The two branches from 1a**: each was 0 commits beyond `origin/main` and was deleted with
  `git branch -d`.
- **Locks**: none had to be lifted, because no worktree was left registered: each read after a
  round found the main checkout alone in `git worktree list`, after round 1a too, so no lock line
  was left.
- **Other processes**: no worktree was locked by any process other than the session's own.

Nothing the probe made is left.

## Two real passes the same day

The same session ran two plugin passes after the probe, on
[#918](https://github.com/trulsjo/realistic-fusion-refreshed/pull/918) and
[#919](https://github.com/trulsjo/realistic-fusion-refreshed/pull/919), each with its five
reviewers spawned in one message with `isolation: "worktree"`, and on #919 a verifier after them.
In both the session ran nothing in a reviewer's worktree until every completion notice had arrived.

| Pass | Isolated spawns | Refused | Left after the notices |
|---|---|---|---|
| #918 | 5 | 0 | the five worktrees, each clean and unlocked, and their branches |
| #919 | 6 | 0 | the six worktrees, each clean and unlocked, and their branches |

**Unlike the probe's, these worktrees were not taken down when their agents finished.** Each
pass's brief has its agent run `git checkout --detach` to the pull request's head first, and
afterwards `git worktree list` showed each of the eleven at that head; a probe agent ran no
checkout. *Inferred* from those two facts, and not tested: the checkout is what kept them. The
session removed both passes' worktrees as `/plugin-pass` step 4 says. By their completion notices,
#918's reviewers ran for 102 to 153 seconds, and #919's for 45 to 54, its verifier for 27.

## What it suggests for `/plugin-pass` step 2

These suggestions are not decisions. Step 2 is not changed here.

- **The count is not the cause on its own**, *inferred* from three facts: five isolated spawns in
  one message went through twice here, three and then two went through twice, and #890, #894,
  #906, #911, #918 and #919 spawned five in one message with none refused. The refusals are
  intermittent, so this does not rule the count out as one condition among others.
- **The probe did not reproduce the conditions of a real pass.** A reviewer checks out the pull
  request's head and reads the change, on the two passes above for 45 to 153 seconds. A probe
  agent did neither, and by their completion notices ran for 15.2 to 30.2 seconds. The refusal may
  depend on one of those, and this probe cannot say which.
- **One thing the probe did see is close to two refusals.** #901's said, as #882's comment on
  that pass quotes it, that "the protected checkout C:/src/factorio/realistic-fusion-refreshed has
  git metadata that could not be resolved", and to "remove the corrupt .git entry"; #916's row
  says the two refused worktrees held no checkout. Round 1a left a `.git` file naming metadata
  that was gone, in the two worktrees the session had read while they were being removed, by the
  harness as Results infers: in agent worktrees, not in the protected checkout #901's names.
  *Inferred* from that likeness, and not tested: a git command run in a reviewer's worktree while
  it is torn down can
  leave what a later isolation check refuses. If so, step 2 would avoid running anything in a
  reviewer's worktree until its completion notice has arrived.
- **The twenty worktrees started at the commit `main` and `origin/main` both held, not at the
  branch the session was on.** On #901 the refused worktree sat at `main`'s head, by #882's
  comment on that pass. Whether the tool starts from `main` or from `origin/main`, the probe
  cannot say, since the two were the same commit. `docs/agents/plugin-pass.md` already allows for
  either: a reviewer's brief gives the pull request's head, and its first command is
  `git checkout --detach` to it. This probe asks nothing new of step 2.

The `!` fallback was not exercised, so this note says nothing about why it made no worktree on
#881.
