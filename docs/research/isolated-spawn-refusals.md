# Isolated spawns: twenty asked for, none refused

Measured 2026-12-07 ([#882](https://github.com/trulsjo/realistic-fusion-refreshed/issues/882)) on
**Claude Code 2.1.337** with git 2.56.1.windows.1, Windows 11, in a session not running under
herdr (`HERDR_ENV` unset). **Facts only.** Nothing in `/plugin-pass` or
`docs/agents/plugin-pass.md` changes with this note.

## The question

The plugin pass spawns five reviewers with `isolation: "worktree"`, and on most passes since #870
one or more of those spawns was refused, with "its git identity could not be verified". The refused
place has moved: the fifth on #876, #881, #887 and #889, the second, fourth and fifth on #870, the
third on #901. The ticket holds both refusal texts and the lock lines that followed them. The
question here is whether the count of spawns in one message, or their arrangement over messages,
makes the tool refuse.

## Method

Each spawn was a read-only agent on the Haiku model, asked only to report `git rev-parse HEAD` and
its working directory. Four rounds of five:

- **1a and 1b**: five spawns in one message.
- **2a and 2b**: three spawns in one message, then two in the next, sent before any of the three
  had finished.

Before the first round `git worktree list` held only the main checkout and no `worktree-agent-*`
branch existed. The session's `claude.exe` was pid 697504, by the shell's chain of parent
processes: `pwsh` 233488, `cmd` 381708, `claude.exe` 697504. After each round, once every agent's
completion notice had arrived, `git worktree list --porcelain`, `.claude/worktrees/`,
`.git/worktrees/` and `git branch --list "worktree-agent-*"` were read from the main checkout.

## Results

| Round | Arrangement | Spawned | Refused | Left after the round |
|---|---|---|---|---|
| 1a | five in one message | 5 | 0 | 2 directories, 2 branches |
| 1b | five in one message | 5 | 0 | nothing |
| 2a | three, then two | 5 | 0 | nothing |
| 2b | three, then two | 5 | 0 | nothing |

**No spawn of the twenty was refused**, so there is no refusal text to record from this probe.
Every agent reported `6baf81bb8ea59f8f39618eec3cae614f0f1bc022`, which was `origin/main`, and not
the head of the branch the session was on, three commits beyond it. Each reported its own directory,
`.claude/worktrees/agent-<id>`.

**While the agents ran, each worktree was locked by the session's own `claude.exe`.** Read during
round 1a, before any agent had finished, one of the five entries:

```
worktree C:/src/factorio/realistic-fusion-refreshed/.claude/worktrees/agent-a0d3e640e88d31041
HEAD 6baf81bb8ea59f8f39618eec3cae614f0f1bc022
branch refs/heads/worktree-agent-a0d3e640e88d31041
locked claude agent agent-a0d3e640e88d31041 (pid 697504)
```

The other four were the same but for the id. That is the shape of the lock lines #881's and #901's
passes left on refused worktrees, with the session's own pid.

**A clean agent's worktree is taken down by the harness when it finishes**: the directory, its
entry under `.git/worktrees/` and its branch. In rounds 1b, 2a and 2b, read between notices, a
finished agent's worktree was gone while an unfinished one's was still listed and locked, and after
the last notice nothing of the round was left.

**Round 1a left two half-removed worktrees.** Between the agents' reports and their completion
notices, the session ran `git -C <worktree> status --short` and `ls` in each of the five worktrees.
Two of them, `agent-a0d3e640e88d31041` and `agent-ab667292f761216fb`, were then left as a directory
holding only a `.git` file, `gitdir: ../../../.git/worktrees/agent-<id>`, which named an entry that
no longer existed. Their branches were also left, with no commit beyond `origin/main`. `git worktree
list` no longer listed them, so no lock line was left either. In 1b, 2a and 2b the session read no
worktree until every notice was in, and nothing was left behind.

## Cleanup

As `/plugin-pass` step 4 does, and only for the probe's own:

- **The two directories from 1a**: each held only the `.git` file, with nothing to lose, and was
  removed with `rm -r`. `git worktree remove` cannot act on a worktree that it no longer lists.
- **The two branches from 1a**: each was 0 commits beyond `origin/main` and was deleted with
  `git branch -d`.
- **Locks**: none had to be lifted, because the harness had removed every locked worktree itself.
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
| #918 | 5 | 0 | the five worktrees, each clean, and their branches |
| #919 | 6 | 0 | the six worktrees, each clean and unlocked, and their branches |

**Unlike the probe's, these worktrees were not taken down when their agents finished.** Each
pass's brief has its agent run `git checkout --detach` to the pull request's head first, and on
#919 `git worktree list` showed each of the six detached at that head afterwards; a probe agent ran
no checkout. Where #918's worktrees stood was not read. The session removed both passes' as
`/plugin-pass` step 4 says. On #919 each reviewer ran for 45 to 55 seconds and the
verifier for 27, by their completion notices.

## What it suggests for `/plugin-pass` step 2

These suggestions are not decisions. Step 2 is not changed here.

- **The count is not the cause on its own.** Five isolated spawns in one message went through
  twice, and so did three and then two. The refusals the review figures record did not come from
  asking for five.
- **The probe did not reproduce the conditions of a real pass.** A reviewer checks out the pull
  request's head and reads the change, and its session does git work in its own checkout
  meanwhile. A probe agent did neither, and ran for 15 to 30 seconds. The refusal may depend on one
  of those, and this probe cannot say which.
- **One thing the probe did see is close to #901's refusal text.** That refusal said to "remove
  the corrupt .git entry". Round 1a produced exactly such an entry, a `.git` file naming metadata
  that was gone, in the two worktrees the session had read while the harness was removing them.
  That suggests, without proving, that a git command run in a reviewer's worktree while the
  harness tears it down can leave what a later isolation check refuses. If so, step 2 would avoid
  running anything in a reviewer's worktree until its completion notice has arrived.
- **The worktree starts at `origin/main`, not at the branch the session is on.** On #901 the
  refused worktree sat at `main`'s head, and so did all twenty here. `docs/agents/plugin-pass.md`
  already allows for it: a reviewer's brief gives the pull request's head, and its first command
  is `git checkout --detach` to it. This probe bears that out, and asks nothing new of step 2.

The `!` fallback was not exercised, so this note says nothing about why it made no worktree on
#881.
