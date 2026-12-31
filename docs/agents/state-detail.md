# Repository state — the detail and the dated history

What the State section of the root [`CLAUDE.md`](../../CLAUDE.md) carried until 2026-10-12 (#591)
and no longer does. That section loads into every session on every turn; it now says what loads,
what each gate proves in a line, and when to run them. This page has the rest: when each gate
gained each check and by which ticket, what each check cannot see, and what was measured.

**Read this page** when a gate's pass or failure has to be interpreted, when a gate or its
self-test is being changed, and when a sentence of the State section is wanted with its date or its
ticket. Working on a mod does not need it.

**#874 moved more on 2026-11-15**, from the whole of `CLAUDE.md` and not the State section alone:
the clauses that dated something by its ticket, in *The clauses moved on 2026-11-15*, which says how
it holds them. The paragraph below is about #591's five.

**Each of the five passages below is as it stood in `CLAUDE.md` when it was moved**, word for word,
so "this file" and "here" in one mean `CLAUDE.md`. Four of the five were whole paragraphs. Where the
State section keeps a shorter paragraph in a passage's place, that paragraph is what is current and
the passage here is its detail. **The passages are not edited.**

**A change to a gate adds a dated line here**, under *Added since 2026-10-12* at the foot, in the
commit that changes the gate. `CLAUDE.md` changes only when what the gate proves in a line has
changed.

## What each gate checks, and since when

The second paragraph, in place of which the State section now has the list of gates.

Verification here is by running the game, not by reading. `tests/*.lua` cover the pure simulation
outside Factorio; `scripts/check-*.ps1` and `scripts/load-check.ps1` create real maps and assert
against them, and `load-check.ps1` is where the invariants tying the simulation to the prototypes
are enforced. Since #250 it also fails when a `graphics/rendered/<machine>/manifest.json` disagrees
with the live prototype's footprint or connections, by asking `tools/extract-geometry.py` again, and
since #344 when a socket is DRAWN at a height no vanilla pipe would meet, by reading the sheet with
`tools/check-socket-height.py` — which since #356 also fails when `rf_blender.SOCKET_Z` itself stops
predicting the height vanilla draws its pipe at, so a wrong constant is caught before anything is
rendered from it. **That gate covered only a socket a player can plumb until #392**, which levelled
every contained socket to the same height (ADR 0036) and took the filter out; it now measures nine
sockets across the two rendered machines where it measured six. Since #373 a **second** sprite gate
sits beside it: `tools/check-socket-parts.py` takes the same strip apart and fails when a piece of a
socket is not drawn as far above its axis as below it, or is not the width the model recorded
drawing it. It covers CONTAINED connections as well as plumbable ones, because that is a claim about
the renderer rather than about meeting a pipe, and it reads no vanilla sheet — vanilla's barrel is
symmetric, so "proud by the same amount above and below" is the same assertion. **All three need
Python on PATH, and the two sprite gates need `pillow` and `numpy` in it** — the only third-party
Python this repository's gates require, and the one prerequisite that is neither Factorio nor
Blender. A missing one is a failure with a message, not a skip. **The categories on a manifest's
connections are compared as a subset, not for equality**, and the #250 gate is the only one that
looks at them: an addition is allowed because a coexisting mod writes one legitimately — Krastorio 2
puts `kr-steel-pipe` on machines it never heard of — while a category being taken away is reported.
The containment floor covers only what carries a category; it skips any connection left `default`,
which since #86 is three of the heat exchanger's six — its water pair and its steam outlet — where
before it was all six. (`probe-connection-categories.ps1` reports on the same shape, but a probe
asserts nothing.) The `added-category` and `replaced-category` halves of `-SelfTest` are the
canaries, one for each direction, and `added-category`'s victim is chosen as an UNCONTAINED
connection for exactly that reason. **A half is cited by name, never by ordinal** (#411, #416): a
half inserted above one renumbers every half after it, and a sentence pointing at the wrong half
still reads as true. `scripts/locale-check.ps1` and `scripts/name-check.ps1` only dump prototypes
and create no map, so a pass there says nothing about runtime. `scripts/ship-check.ps1` runs no game
at all — it is the check about the claims the mods make about themselves: the two statements ADR
0003 and ADR 0006 oblige them to make, the credits, the licence files, and since ADR 0023 the assets
dependency floor. That last one is the only invariant here that **cannot** fail on this machine —
the dev loop junctions the current assets mod, so every sprite path resolves whatever the floor
says, and a stale floor fails only in a player's log. Since #151 it also asserts one thing that is
not a claim about the mods at all: that every script in `scripts/` which declares a `.SYNOPSIS`
answers `Get-Help`. It lives there because it has the same shape as the rest — prose no other gate
can see, checkable without starting a game. Since #416 it has a `-SelfTest` of its own, which is
new: it proves the shared self-test runner in `factorio-lib.ps1` and section 9's citation rule, in
both directions. Since #616 it also proves section 10, which fails a row of a research note's `##
Current figures` table whose Section link names no heading or whose figure the note does not write.
Since #649 it proves section 11 as well, which fails a table in tracked markdown whose delimiter
row, or any row under it, has a cell count that is not its header's: the part of how a table renders
on GitHub that needs no browser. It reads a table that has a delimiter row and whose lines start
with a pipe, or since #652 with a pipe after their blockquote marks, and no other. Inside a
blockquote it also fails a row that has lost its `>`. Since #646 it proves section 12 too, which
fails a prose line over 100 characters in the files `docs/agents/code-review.md` names as wrapped at
that width: that file, `docs/agents/review-figures.md`, the pre-PR review skill, and since #672 the
two pages beside that file, `code-review-history.md` and `code-review-evidence.md`, and since #667
this file and `scripts/CLAUDE.md`. It leaves alone a table row, a line inside a code fence, a
heading, front matter, and a line with no space to break it at; a fence opened inside a blockquote
it does not see, and reads as prose. Its two halves prove that scan of the lines; the check of the
sentence against the script's own width and file list names what it requires, and has none. Since
#662 section 12 also fails a figure grouped in thousands that is split across a line end in those
files, with two more halves that prove that scan, and its failures name `tools/rewrap.py`, which
rewraps the paragraph a line sits in. It fails two unrelated numbers the same way when the first has
one to three digits and the second exactly three; the section comment says why. The other eight
sections it runs on a plain invocation are unchanged and still have no self-test, for the reason its
help block gives. Run them rather than reasoning about whether a change is safe. How two of the
self-tests are built, where the packer's went, and the two traps the `-FromZips` one already fell
into, is in `scripts/CLAUDE.md`.

## What the harness shares

The paragraph after the packer's. The State section keeps that every gate needs the submodule and
where the fetcher is run from.

**The harness under it is shared; the checks are not.** Since #457 `load-check.ps1` builds its mod
directory, loads and dumps through `vendor/grado-factorio-tools/scripts/load-harness-lib.ps1`, and
since #456 the third-party sets come from the shared `fetch-mods.ps1`, pinned in
`scripts/mod-sets.psd1`. Both need the submodule initialised — `git submodule update --init`, the
same step the commit hook already asks for — and the fetcher fills `.mod-cache/<set>` of the
directory it runs in, so run it from the repository root. Since #950's pin it puts there links into
one store of mods that every project on the machine shares, outside the repository
(grado-factorio-tools#648). Since #458 `factorio-lib.ps1` takes the same harness for every script
that sources it, so every gate here needs the submodule, the one that starts no game
(`ship-check.ps1`) included. From #462 until #608 none of the harness's functions
was defined a second time in this repo. **Five are again since #608's pin**, `733821b`
(2026-10-12): `Get-ModLinks`, `Get-LocaleFailure`, `Invoke-FactorioStep`, `Invoke-SelfTestHalves`
and `Test-SelfTestRunner`, which the tools repository took from `scripts/factorio-lib.ps1`
(grado-factorio-tools#100). That file defines its own after it sources the harness, so its own are
the ones that run; #675 deletes them.

## What `run-gates.ps1` runs, why, and how long it took

The State section keeps what it runs, when to run it and what it leaves out.

**`scripts/run-gates.ps1` runs them all in one step** (#567): the Lua suites, `ship-check.ps1`,
the default `load-check.ps1` and every `scripts/check-*.ps1` it finds, one at a time, one line
per gate, exiting non-zero and naming each gate that failed. Since #659 it also runs the
`--self-test` of three scripts under `tools/` that are not gates and that nothing else checks:
`refuse-hanging-bash.py`, the hook that refuses a Bash command which would hang, which holds
a heredoc of over 60 lines (#666), or which on Windows holds two backslashes in a row (#682), and
`review-usage.py` and `rewrap.py`, which a session runs by hand. Each is a line of its own, after
the Lua suites. **Run it on a branch that combines
more than one ticket, before the review.** Each ticket's author runs the gates its own change
touches, and #557 was broken between tickets: #555 changed how `control.lua` writes
`UPDATE_INTERVAL`, which `check-pooling.ps1` reads by its shape. It took 4 min 45 s for 21 gates
on this machine on 2026-10-05 with nothing else running, and 24 min 50 s the next day beside six
subagents: **run it before or after a subagent fan-out, not during one** (#617; the script's help
has the figures; the 21 was before #659 added three). It runs no probe, no gate's
`-SelfTest`, and not `load-check.ps1 -FromZips`, `locale-check.ps1` or `name-check.ps1`; its
own `-SelfTest` proves with stand-in gates that a failing gate is named and not swallowed.

## What the workflow runs

The State section keeps what runs unattended, what stays manual and that the check is advisory.
The rest of this passage is as it stood on 2026-10-20 (#730), and is not kept up: the workflow has
gained checks and self-tests since, and a second file, as the dated lines at the foot say.

**One workflow runs four checks and four self-tests unattended** (#599, #659, #730).
`.github/workflows/gates.yml` is the only file under `.github/`, and it runs the game-free gates —
the ones that need neither Factorio nor Blender — on a pull request and on a push to `main`: each
`tests/test-*.lua`, `ship-check.ps1`, and `commit-check.ps1` over the commits that event brought.
Since #659 a third job runs the `--self-test` of the same three scripts under `tools/` that
`run-gates.ps1` runs. Since #730 a job runs the shared `pr-body-check.ps1` on a pull request's body,
again when the body is edited, which no other job runs on, and the `pwsh` job, "ship-check and
commit-check", runs that script's `-SelfTest`; `run-gates.ps1` runs neither. A pull request with a
merge conflict gets no run at all, which looks the same as one not yet run. The one other check
nobody starts by hand is the `commit-msg` hook in the Commit messages section, which a clone opts
into and a commit triggers. **What stays manual is the rest of what `run-gates.ps1` runs, and
everything else it leaves out**: the default `load-check.ps1` and each `scripts/check-*.ps1`, then
`load-check.ps1 -FromZips`, `locale-check.ps1`, `name-check.ps1`, the probes and the gates' own
self-tests. A green check says nothing about any of those. **The check is advisory**: `main` has no
branch protection, so a red one blocks no merge.

## Three facts about the research ladders

Three sentences of the first paragraph, which stood between "all three are per force" and the
sentence on the three fluid families.

**The heating ladder is the only one that costs a player anything to hold** — it raises the
reactor's draw as well as its output, from a ~56 MW D-D line to ~81 MW. It is also the SECOND of the
three to move a spec field a density curve depends on, which is why `control.lua`'s curve cache is
keyed on confinement time AND heating power; the plant-efficiency ladder is the odd one out there,
reaching `step()` as an argument and never as a spec field (ADR 0020 decision 5). All three resolve
through one rung walk since #424.

## The clauses moved on 2026-11-15

#874 moved the history that had grown back into `CLAUDE.md` after #591: 16 clauses dating
something by its ticket, "since #" and a number, on `main` at `cbadaca`, most of them a gate's
check. Each passage below is the sentences, or the part of a sentence, that held them, word for
word as it stood there, with where it stood and what `CLAUDE.md` says in its place named before it.
`scripts/ship-check.ps1` section 20 now fails the file when it holds more such clauses than that
section's floor.

The bullet for `models/test_rf_blender.py` in the State section's list of gates, which now names
the same checks with no ticket but #800's and #810:

- **`models/test_rf_blender.py`** pins the arithmetic the rendered sheets are declared from,
  #800's footprint-edge check, since #803 the kit's arithmetic, and since #825 the named streams
  parts draw from and that no file under `models/` but `rf_blender.py` imports the global
  `random`, and since #827 that neither rendered machine's build script names a part that draws
  from a loop's counter, and since #805 a texture's provenance record, and since #851 that every
  rendered manifest's measured shadow reach lies inside its margin, without Blender (#810).

The end of the bullet for `scripts/ship-check.ps1` in the same list, which now names the four
checks in one sentence, with section 20 added to it:

`.rig-reports/` (#794). Since #812 it also fails a run during which a tracked file or the index
changed, naming each path. Since #817 it also fails a commit hash cited in prose outside the
record pages that `origin/main` does not reach, naming its file and line. Since #805 it also
fails a file in a model directory that is not one a model is made of, a mesh included, and a
texture without a CC0 record in `textures.json` that matches its bytes (ADR 0043). Since #852
it also fails a rendered model whose vertex count or `.blend` size more than doubles against
`origin/main`'s manifest, unless a commit on the branch carries a `Model-Growth:` trailer naming
the machine.

The end of the first sentence of the paragraph on `scripts/run-gates.ps1`, which now also says that
the `pre-commit` hook refuses a commit during a run (#872):

`scripts/check-*.ps1` it finds, one at a time, one line per gate, exiting non-zero and naming each
gate that failed, and since #812 each tracked path that changed while it ran.

The last two sentences of the paragraph on probes:

Since #589 a `probe-*.ps1` that sources `scripts/factorio-lib.ps1` leaves what it last printed in
the git-ignored `.probe-reports/`, in a file named for the probe and its arguments: a figure in a
note is checked against that file. Since #794 each `scripts/check-*.ps1` keeps its last run's
output in `.rig-reports/`.

A sentence of the v1 target's bullet under *The rule that matters most here*, which now cites #767
in parentheses:

The mods declare 2.1 since #767, which is what the State section describes.

A sentence of the bullet on citing code by symbol under Conventions, which now has no ticket in it:

Since #303 `scripts/ship-check.ps1` gates **two** of the three shapes this takes — a path with a
line number on it, and a backticked `:155` continuation inheriting a path named earlier on the same
line — across every tracked `.md`, `.lua`, `.ps1`, `.py` and `.js`.

The end of the first sentence of the paragraph on `.githooks/pre-commit` under Commit messages,
which now also says the hook refuses a commit during a run:

to a file git does not track, since #710 a link whose `#fragment` names no heading, or since #860
a figure grouped in thousands split across a line end.

## Added since 2026-10-12

One line for each change to a gate, newest last, with its date and its ticket.

- 2026-10-12, #675: `scripts/factorio-lib.ps1` no longer defines `Get-ModLinks`,
  `Get-LocaleFailure`, `Invoke-FactorioStep`, `Invoke-SelfTestHalves` or `Test-SelfTestRunner`.
  Every script that sources it runs the tools submodule's, and `ship-check.ps1 -SelfTest`'s
  `self-test-runner` half runs the canary in the submodule's `scripts/self-test-halves.ps1`.
- 2026-10-12, #658: `ship-check.ps1`'s section 11 is the tools submodule's
  `scripts/markdown-check.ps1 -All` and no longer a table check of its own. It reads every tracked
  `.md` as staged, not as it is on disk. Its three `-SelfTest` halves and its floor of 420 tables
  went with the old section. A row of a quoted table that has lost its `>` is no longer caught. The
  check took 144 s over 114 files on 2026-10-12, inside a `ship-check.ps1` that took 66 to 80 s
  without it by #658's account. A `pre-commit` hook runs the same check on the staged `.md` files.
  Run by hand on 2026-10-12 with a staged page linking to a file git does not track, the hook
  exited 1 and named the page and its line 3. In a scratch repository with the hook and no
  submodule, it said the staged Markdown was NOT checked and the commit went through.
- 2026-10-13, #677: `scripts/locale-check.ps1` is deleted, and the locale check is the tools
  submodule's `scripts/locale-check.ps1`, run by the command in the root `CLAUDE.md` with the three
  mods and `-Prefix rf-`. Run once each on 2026-10-13 against Factorio 2.0.77, before the deletion,
  the two printed the same but for their first line: 135 prototypes on base 2.0 and 165 with
  `-With space-age`. The shared one declares `custom-input` nameless beside `animation`; this
  repository defines no custom input.
- 2026-10-13, #676: the tree viewer, its template and its layout probe are deleted from `scripts/`
  and are the tools submodule's. `ship-check.ps1`'s check of cited `docs/` paths reads `scripts/`
  and `docs/`, so the three research notes those files cite are no longer checked from them:
  `get-history-semantics.md`, `tech-tree-dump-fields.md` and `tree-layout-levers.md`. Nothing
  replaces that. No check was changed, only the section's comments.
- 2026-10-13, #611 and #620: `check-brownout.ps1` asserts what it did. The line its recover check
  prints no longer says "net positive throughout": it says the 300 s are net positive taken
  together, which is what the check measures. One sentence of the report it writes with `-Report`
  no longer places the D-T cells on the clamp. On 2026-10-13 the `recover` cell was net negative
  for its first fifty seconds; `docs/research/d-t-ignition.md` has the reading.
- 2026-10-14, #693: `check-brownout.ps1` asserts what it did and prints one line more. Beside
  its recover check it prints how long the `recover` cell is net negative once the supply returns
  and its worst stretch of the ten-second trace, as a note and not a check, so the
  count of checks is unchanged.
- 2026-10-14, #697: `ship-check.ps1`'s section 6 also fails a `scripts/` or `tools/` path cited in
  prose that does not exist at the root, in one of the three mods or, written from the root, in the
  tools submodule. It reads `scripts/` and the pages under `docs/` that say how things are, and
  leaves out the records: `docs/adr/`, this page, the two review history pages and
  `review-figures.md`. A path with a line number after it is a predecessor's or a third party's,
  and is left alone. Research notes are read, by Truls's choice on #706: they cite 29 probes in
  275 citations. Its pattern run over every file on `main`, records and notes included, found
  sixteen hits. Three were in `ship-check.ps1`'s own comments and five in notes; all eight were
  fixed but one note's predecessor path, cited by line. The other eight are in records. A floor of
  ten citations and the `dangling-script-caught` half hold it.
- 2026-10-14, #703: `ship-check.ps1`'s section 12 holds `docs/agents/plugin-pass.md` to the wrap
  width too, the page that took the plugin pass's half of `code-review.md`'s fourth rule, and the
  sentence it checks in `code-review.md` names the page. No check was changed but the list of files.
- 2026-10-15, #710: the tools pin moved to `94d7c56`, whose Markdown check fails a link whose
  `#fragment` names no heading and reads the links in a table's body rows, which it skipped
  before, so section 11 and the pre-commit hook now fail a `## Current figures` row's dangling
  Section link. Section 10's own anchor code was removed, decided by Truls on 2026-10-15 in the
  session that implemented #710, and recorded on #710's pull request: section 10 still fails a row
  whose Section cell holds no link, and its `figure-anchor-resolves` half became
  `figure-section-linked`, which plants a row with no link beside one with a dangling link.
- 2026-10-20, #730: `.github/workflows/gates.yml` runs the tools submodule's `pr-body-check.ps1`
  on each pull request's body, with `edited` among its triggers and every other job skipping that
  event, and its `-SelfTest` in the `pwsh` job. The pin moves to the commit that gave the
  script its heading check.
- 2026-10-20, #575: `check-pooling.ps1` bounds its three write-shape rows and six writer rows
  below 0.98, as #565 bounded its four bookkeeping rows, and its `all-arrives-refused` half
  requires all thirteen to fail by name under the input-box canary.
- 2026-10-20, #578: `Get-ModTreeFingerprint` and `Test-ModTreeUnchanged` moved from
  `load-check.ps1` to `scripts/factorio-lib.ps1`, and the `-SelfTest`s of `check-pooling.ps1` and
  `check-hc.ps1` now fail when a file under the mod directories changed during the run, as
  `load-check.ps1`'s did. `run-gates.ps1 -SelfTest` gained `exit-code-names-failure` and
  `exit-code-clean`, which run the script as its own process over stand-in gates.
- 2026-10-21, #740: both reactors' plasma box is `input` (ADR 0040), so every gate that builds a
  reactor now runs on that box. `check-breeding.ps1`'s help names the box as `input`; nothing it
  asserts changed.
- 2026-10-21, #741: `check-pooling.ps1` asserts shared feed and unshared heat in 65 checks, where
  it characterised the `input-output` box in 125. It gains a heater-fed `feed` cell and a `full`
  cell built 2H1 that reaches a full line inside the run (#574), and loses the mixing-loss,
  write-shape, writer-count, ramp and probe rows. Its `-SelfTest` gains
  `shared-heat-refused`, which loads a canary putting the `input-output` box back and requires
  the ten rows that say heat is not shared to fail by name; it replaces `all-arrives-refused`.
- 2026-10-22, #751: `load-check.ps1` holds every committed `models/*/geometry.json` against the
  loaded dump, through the comparison its rendered-art check gives a manifest, so a machine with a
  geometry and no render is held too. Three were held by nothing until then: the aneutronic
  reactor, the direct energy converter and the lithium blanket. Its `-SelfTest` gains
  `stale-geometry`, which plants a copy of the first committed geometry with one connection's
  `production_type` flipped and requires a row on that machine's connections and no other. It
  cannot see a geometry nobody committed, nor a model built from a geometry since regenerated:
  `models/render.py` compares that hash.
- 2026-10-22, #756: `ship-check.ps1` section 13 reads each `scripts/*.ps1` that calls
  `Invoke-SelfTestHalves`, takes its half names from the `@{ Name = '...'; Body` entries it hands
  the runner, and fails each half its `.PARAMETER SelfTest` help leaves out when that help names at
  least one; it prints the gates it skipped for naming none, `name-check.ps1` and `ship-check.ps1`
  on that day, and a floor of eight gates holds the scan. `run-gates.ps1`'s help names
  `failing-gate-reported` and `missing-executable-fails`. Its `-SelfTest` gains
  `unnamed-half-caught` and `help-naming-none-skipped`. It cannot see whether what the help says of
  a half it names is true, nor prose that describes kinds of half: that stays the reviewer's.
- 2026-10-23, #762: `ship-check.ps1` section 14 fails a line that diffs or logs against the local
  `main` (`main...HEAD`, `main..HEAD`) or fetches into it (`main:main`) in a fixed list, the two
  review skills, both `CLAUDE.md` and `scripts/run-gates.ps1`, and fails a missing one of those.
  Run over those five files as they were before #758 merged, at 3d04085, its pattern finds nine
  lines: the seven in the two skills that hold one of the three forms, `CLAUDE.md`'s
  markdown-only test and `run-gates.ps1`'s. Its `-SelfTest` gains `local-main-read-caught` and
  `origin-main-read-passes`. It cannot see a base written another way, such as
  `git merge-base main HEAD` or a bare `git diff main`, nor any file it does not list.
- 2026-10-25, #765 and #753: the tools pin moves from `6385486` to `e68c331`. Wherever the body
  check runs, in `gates.yml` and before each `gh pr create` and `gh pr edit`, it now also fails a
  body missing `**Before:**` or `**After:**` under `## Evidence`, or `**Door:**` or
  `**Blast Radius:**` under `## Merge Danger`. The mods the tools scripts write for the game
  declare line 2.1. At `6385486` a 2.1.23 game refused `tree-viewer.ps1`'s exporter,
  `treeview-history`, and the locale check's self-test mod `localecheck-good`, each for declaring
  2.0, and `load-harness.ps1 -SelfTest` failed the four cases that load one, printing no reason
  from the game. `markdown-check.ps1`'s `-All` and no-argument forms and `commit-check.ps1`'s
  forms print the same as before. `load-harness-lib.ps1`, `pack-mods.ps1` and `mod-info.ps1`,
  which both of those dot-source, change in comments only. The locale check's run names no
  bundled mod as "none (base only)", where it said "none (base 2.0 only)".
- 2026-10-25, #768 and #777: `scripts/factorio-lib.ps1`'s rig Lua gains `rf_fluidbox`, 2.0's
  `LuaFluidBox` on 2.1.23's index methods, and `rf_plasma_feed`, which feeds a reactor's box
  through a rig-only `rf-pump` on a void energy source, declared beside the infinity pipe by `Write-PlasmaFeed`.
  On 2.1.23 an infinity pipe in `at-least` or `add` mode resets a segment at another temperature
  to its filter, and the reactor's box shares the segment on its face, so a feed bolted to it
  undoes every step. `check-blanket.ps1` is ported onto both and passes on 2.1.23, 55 checks and
  no failures. `check-aneutronic.ps1`, `check-breeding.ps1`, `check-buffer.ps1`, `check-d-t.ps1`,
  `check-efficiency.ps1` and `check-observability.ps1` feed through `rf_plasma_feed` too, and the
  buffer, efficiency and observability rigs load the rig Lua for it. `check-buffer.ps1` and
  `check-efficiency.ps1` build their pumped feeds on 2.1.23 and then stop on their own
  `fluidbox` reads, `check-buffer` in `on_init` (run 2026-10-25) and `check-efficiency` on its
  first tick (run 2026-10-26). The other four stop before any tick runs: three on a `fluidbox` read in
  `on_init`, and `check-observability.ps1` at load, on a prototype's `.volume`. Those reads are
  #769 to #771's, so none of the six has fed a reactor through it yet.
- 2026-10-25, #767: every mod a gate here writes for the game, each `check-*.ps1` rig and the
  canaries of `load-check.ps1` and `check-hc.ps1` included, declares `factorio_version` 2.1 and
  `base >= 2.1.23` where it declared 2.0 and `base >= 2.0.77`. `load-check.ps1`, `name-check.ps1`,
  `check-brownout.ps1`, `check-d-t.ps1` and `check-pooling.ps1` print "none (base 2.1 only)"
  when no bundled mod is enabled. `name-check.ps1`'s help says a set pinned at a 2.0 release does not load
  beside the mods, so its `-AlsoModDirectory` lanes wait on #772. On 2.1.23 the default
  `load-check.ps1`, its `-FromZips` and `name-check.ps1` pass; no gate's `-SelfTest` has been run
  on 2.1.23. Twelve of the 24 gates `run-gates.ps1` runs fail there, each on its own 2.0 read,
  until #769 to #771.
- 2026-10-26, #787: `run-gates.ps1` and the workflow's tools job run a fourth tool's
  `--self-test`, `tools/review-coverage.py`'s, which builds a repository in a temporary directory.
  It proves that `check` names a commit no review was handed and exits 1, that a recorded reword
  covers the reworded commit, and that a subject recorded under another branch covers nothing.
- 2026-10-26, #769: `check-aneutronic.ps1`, `check-breeding.ps1`, `check-d-t.ps1`,
  `check-confinement.ps1` and `check-heating.ps1` read their boxes through `rf_fluidbox` and a
  box prototype's volume through `get_volume()`, and pass on 2.1.23, with `check-blanket.ps1`,
  which #768 ported. The confinement rig loads the rig Lua for it. What each asserts is unchanged.
- 2026-10-26, #770: `check-brownout.ps1`, `check-buffer.ps1`, `check-containment.ps1`,
  `check-efficiency.ps1` and `check-hc.ps1` are ported the same way, and pass on 2.1.23.
  `check-efficiency.ps1` empties a reactor's energy box by reading it and clearing it, since 2.1's
  `remove_fluid` takes a box index. `check-hc.ps1` reads a generator's fluid usage and power output
  through `get_fluid_usage_per_tick()` and `get_max_power_output()`, and `check-containment.ps1` a
  recipe's category through `categories`. `check-buffer.ps1` holds the two assembling machines to
  16/15 of their declared buffer, like every other non-accumulator, since on 2.1.23 they hold
  10,666,666.67 J where on 2.0.77 they held their usage plus drain times 16/15.
- 2026-10-26, #771: `check-observability.ps1` passes on 2.1.23 as #768 left it. `check-pooling.ps1`
  asserts ADR 0042: on `pair`, `trio`, `five`, `bare`, `piped`, `feed` and `full` every reactor
  reads the westmost's amount and temperature to a relative 1e-6, the unpowered ones included, and
  `mix` reads one temperature as soon as one end is written. The floor rows, `feed`'s unshared-heat
  row and the nine bookkeeping rows are gone: the captured step, and for each of `solo`,
  `solopipe`, `bare` and `piped` its buffer row and its share kept. Its `-SelfTest` half `split-runs-refused` runs the
  rig with `-BreakRuns`, which leaves one pipe out of every bridge, and requires the seven one-pool
  rows to fail by name. It replaces `shared-heat-refused`, whose `input-output` canary stood for a
  box that shares heat, which on 2.1 the shipped box does too. `run-gates.ps1` passes all 25 gates
  on 2.1.23.
- 2026-10-26, #794: every `scripts/check-*.ps1` that dot-sources `scripts/factorio-lib.ps1` leaves
  what it printed in the git-ignored `.rig-reports/`, through `Start-RunReport`, which was
  `Start-ProbeReport` and still keeps a probe's in `.probe-reports/`. Rigs now print under the
  invariant culture, as probes do since #577. `ship-check.ps1` section 15 fails a rig that does not
  dot-source the library, and runs a stand-in rig that prints a line and throws in a scratch
  directory, which must leave a report holding its head, its line and its throw. Its `-SelfTest`
  halves `unsourcing-rig-caught` and `unreported-run-caught` prove each check can fail.
- 2026-10-27, #810: `run-gates.ps1` runs `models/test_rf_blender.py` as a gate of its own, named
  `test_rf_blender`, with `python` from PATH and no argument, after the four tools' self-tests;
  `gates.yml` runs it as a step of the tools job. It is a plain script that exits 0 or raises, so
  neither runner's `--self-test` loop could hold it. It is #800's footprint-edge check's
  self-test since #809, and before that it had no runner.
- 2026-10-27, #812: `ship-check.ps1` section 16 and `run-gates.ps1` take a fingerprint of every
  tracked file and of the index, through `Get-TrackedTreeFingerprint` in
  `scripts/factorio-lib.ps1`, before they read anything and again at the end, and fail the run
  naming each path that differs, whatever the sections or gates found; `run-gates.ps1` also
  compares after each gate and names the first gate after which it differed. Git-ignored files
  are not in it. The `-SelfTest` halves `tree-change-caught` and `unchanged-tree-passes` in
  `ship-check.ps1`, and `tree-change-fails` and `ignored-write-clean` in `run-gates.ps1`, prove
  each in both directions on a scratch repository, and `tree-change-fails-run` runs
  `ship-check.ps1` as its own process watching one it edits before section 1, which must fail on
  that file alone.
- 2026-10-27, #813: `gates.yml` also runs on `workflow_dispatch`, started with
  `gh workflow run gates.yml --ref <branch>`, and runs there what a push to `main` runs less the
  commit check, which has no range on that event. The body job runs on a pull request alone, as
  before. GitHub reads the trigger from the copy of the workflow on the branch handed, so on
  `main` the dispatch answers `HTTP 422` until the trigger is merged.
- 2026-10-28, #817: `ship-check.ps1` section 17 fails a word of 7 to 40 hexadecimal characters,
  in the prose section 9 reads and outside the records section 6's `$RECORDS` names, that names a
  commit here which `origin/main` does not reach, with its file and line. A shallow clone or one
  with no `origin/main` fails the section. It stands above section 16, which runs last. Its first
  run, on 2026-10-27, over `main` at `085cf8a` and the branch's prose, which adds no hash to a live
  page, failed nothing. Planted in a worktree, `a7d82ab`, the pre-reword
  copy #815 found, failed on its line and `d2bcdc3` beside it passed. A fresh clone holds no commit
  that no ref reaches, so the workflow passes such a copy as naming nothing; the halves
  unreachable-hash-caught and record-hash-not-read prove the two directions.
- 2026-10-28, #803: `models/test_rf_blender.py` also pins the kit's first arithmetic: how
  `rf_blender.bundle` lays a loom's cables round its centreline, `rf_blender.loom_spread`, and
  that `rf_blender.CABLE_COLOURS` holds only cable rows. It renders nothing, so it cannot see
  whether a loom reads.
- 2026-10-28, #802: `models/test_rf_blender.py` also pins `rf_blender.panel_grid`, how a face
  is cut into inset plates, and that `rf_blender.check_inset` refuses a seam under the cut floor,
  a seam shallower than it is wide and a plate under the raised floor, naming the part.
- 2026-10-28, #804: `models/test_rf_blender.py` also pins the three placements a repeated
  module takes, `rf_blender.ring`, `row` and `stack`, `rf_blender.casing_arc` and
  `rf_blender.casing_points`, `rf_blender.least_gap`, which measures point to point between
  neighbouring parts as placed, a ring's last against its first included, and that `rf_blender.check_gap` refuses a slot under the
  cut floor or shallower than it is wide.
- 2026-10-29, #803: `models/test_rf_blender.py` also pins that `rf_blender.bundle`'s `phase`
  turns a bundle at its start, so two looms on one curve wind differently (Truls, on the
  exchanger's frame).
- 2026-10-29, #825: `models/test_rf_blender.py` also pins `rf_blender.stream`: on a simulated
  build, a part's draws are the same whatever other part is added before or after it, the
  machine's seed and the part's name both reach its stream, and one draw is pinned to a number
  under the system's Python. It also fails when any file under `models/` but
  `models/rf_blender.py` imports `random`, or when that file uses it for anything but
  `random.Random`. It cannot see what a build script draws from one stream, or in what order.
- 2026-10-29, #827: `models/test_rf_blender.py` also fails when either rendered machine's build
  script gives a part that draws a name built from an `enumerate` or `range` counter, as an
  f-string, a `+` or `%` on a string, or a `.format`. Which calls draw is worked out from `stream`
  and `bevel` through the helpers that reach them, a call passing `bev=0` excepted, so `seam`
  draws nothing. It cannot see a counter that reaches the name through another variable, so it
  cannot tell a part named for where it stands from one named for its rank, nor a loop over
  anything else, such as `zip` with a string of letters.
- 2026-10-30, #805: `scripts/ship-check.ps1` section 18 fails each file git tracks, or would add,
  in a directory under `models/` that is not `build.py`, `geometry.json`, `textures.json`, the
  model's own `.blend` or a `.jpg`, `.jpeg` or `.png` whose record in `textures.json` gives the
  licence `CC0-1.0`, an https source and the file's own sha256; it also fails a record with no
  file. Its `-SelfTest` plants one of each fault (`unproven-texture-caught`) and a directory that
  passes (`proven-texture-passes`). It cannot see whether the source page really offers that file
  under CC0, an image under `models/` outside a model directory, or an image packed into a
  `.blend`, which `models/render.py` refuses. `models/test_rf_blender.py` also holds
  `rf_blender.texture_record`, which the build and the render call, to the same record.
- 2026-10-30, #833: `models/test_rf_blender.py` also pins `rf_blender.valve_layout`: a valve's
  facing made square to its run, its body and flanges on the run, its bonnet, stem and handwheel
  in order out along the facing, the hub at the wheel's centre, `reach` at the hub's far face, the
  rim and stem held at the raised floor on a thin run, and a facing within about 11.5° of the run
  refused. It renders nothing, so it cannot see whether a valve reads, and it does not hold the
  body and flanges to the footprint edge, which `models/rf_parts.py` hands to the save-time check.
- 2026-10-30, #834: `models/test_rf_blender.py` also pins `rf_blender.tray_layout`: a cable
  tray's rails standing either side of its bed from the rungs' underside, mitred at a bend, its
  rungs spaced along each straight length as a row is and restarted on the next, a bracket under
  each point with the end ones moved in, the gap between rungs and the rail's height refused under
  their floors, a length straight up refused, and the run the edge check reads, which it refuses
  out of an undeclared east tile and passes along the north edge. It also pins
  `rf_blender.tray_lie`, which lays a loom on the bed and refuses one wider than the tray. It
  renders nothing, so it cannot see whether a tray reads.
- 2026-10-30, #835: `models/test_rf_blender.py` also pins `rf_blender.deck_layout`: a grating
  deck's bars with the edge ones flush to its edges and the rest at the spacing nearest the pitch,
  under its top face, along either axis and moved with its centre; an edge bar marked along the
  bars, and a nosing bar across them that the bars stop at; a toe board on each open edge, marked
  on a walkway edge; an opening cutting only the bars and toe boards it crosses, and a piece
  shorter than a bar is wide left out; and the gap between bars and the bar's width refused under
  their floors, and an edge or a bar direction that is not one refused. It renders nothing, so it
  cannot see whether a deck reads.
- 2026-10-30, #836: `models/test_rf_blender.py` also pins `rf_blender.ladder_layout`: an access
  ladder's facing made level, its stiles either side of the foot from the foot to the top, a rung
  each pitch up to the top, its cage's hoops each midway between two rungs from where the cage
  starts, each an arc from one stile out round the facing side to the other, its bars on the hoops'
  circle from the first hoop to the last and none with one hoop, no cage above the top, and a
  bracket back from each stile every few rungs where it stands off; and the gap between rungs and
  the rung refused under their floors, as are a top not above the foot and a facing straight up.
  It renders nothing, so it cannot see whether an access ladder reads.
- 2026-10-31, #837: `models/test_rf_blender.py` also pins `rf_blender.lug_layout`: a lifting lug's
  eye, thickness and eye height scaled from its width; its outline traced along rays from the eye's
  centre, each inner point on the eye and its outer point on the half-disc top, a side or the base
  along the same ray, the base's corners included; no gap for one lug, neighbours on a ring held
  apart and overlapping ones refused on the cut floor; and a lug whose plate is under the raised
  floor refused, naming it. It renders nothing, so it cannot see whether a lug reads.
- 2026-10-31, #838: `models/test_rf_blender.py` also pins `rf_blender.warning_plate_layout`: a
  warning plate's nine bands for four stripes, a plate band at each end and stripes between; each
  band inside the rectangle and between its two lines of u + v, the bands covering the plate exactly
  once by area; the stripe's width across it; its back set into the face and its front proud; and a
  plate refused, naming it, whose stripes are under the raised floor, whose side is longer than
  `rf_blender.WARNING_PLATE_MAX`, or that has no stripe. It renders nothing, so it cannot see
  whether a plate reads.
- 2026-10-31, #839: `models/test_rf_blender.py` also pins `rf_blender.support_layout` and
  `rf_blender.along`: a pipe support's saddle width scaled from the run's radius; its inner edge on
  the run and its outer edge a thickness out, paired along each ray and spanning its cup about
  straight down; its strap over the top, on the run, thinner than the saddle and lapping into it at
  each end; its stem from inside the saddle into the pad and the pad on the floor, each support's
  from its own height under a run that sags; no gap for one support, two in a row held apart by
  their pads and overlapping ones refused on the cut floor; a support refused, naming it, whose
  saddle is under the raised floor, whose floor is nearer its axis than its saddle's bottom and a
  pad's height, or that is turned off upright; and a run's point and direction where it crosses a
  coordinate. It renders nothing, so
  it cannot see whether a support reads.
- 2026-11-01, #806: `models/test_rf_blender.py`'s shadow-reach check reads the rebuilt heat
  exchanger: its east end post, 1.81 tiles up at x = 7.09, reaching 1.60 tiles past the east edge
  at x = 7.5, where it read a relief valve cap 3.76 up at x = 0.98 against an edge at 2.5. Its lower
  bound falls from 2.5 to 0, since the rebuilt model no longer needs more than 2 tiles. The figures
  are typed into the test, so it cannot see the model change again.
- 2026-11-01, #851: `models/test_rf_blender.py`'s shadow-reach check reads every rendered
  manifest's `frame.shadow_reach_tiles`, which `models/render.py` measures over every mesh and curve
  vertex that casts a shadow, at the declared sun, and holds each sheet's above zero and under
  `frame.margin_tiles`; a planted manifest whose reach is over the margin, and one with none, fail
  it. The hand-typed height and position are gone. On both machines as re-rendered, sheets
  unchanged byte for byte, each recorded reach agrees with the last shadow column of its sheet to
  within 0.012 tiles, and the furthest is the exchanger's west sheet at 2.855, which the old check,
  reading the north sheet's 1.60 alone, could not see.
- 2026-11-01, #852: `ship-check.ps1` section 19 reads each rendered manifest's `model_vertices` and
  `model_bytes`, which `models/render.py` records, against `origin/main`'s copy and fails either
  more than doubling, naming the machine, both figures and both refs, unless a commit
  `origin/main..HEAD` holds carries a `Model-Growth: <machine>` trailer. A machine new on the
  branch, or a manifest on main without the fields, passes; a shallow clone or one with no
  `origin/main` fails. Its `-SelfTest` halves `model-growth-caught` and `model-growth-passes`
  prove it in both directions on scratch repositories.
- 2026-11-01, #850, #853: `run-gates.ps1` runs six tools' self-tests, adding
  `tools/mesh-overlap.py`, which needs Blender, and `tools/compare-sheets.py`, which needs Pillow;
  `gates.yml` runs the first four still, since its runner has neither.
- 2026-11-07, #858: `gates.yml` takes `actions/checkout` at commit
  `3d3c42e5aac5ba805825da76410c181273ba90b1`, the v7.0.1 tag, with the tag in a comment beside it,
  in its four jobs, where it took the moving `@v4`. A tag moved upstream no longer changes what the
  workflow runs.
- 2026-11-14, #860: the tools pin moves from `36b34f7` to `664cbbb`, measured with
  `pin-measure.ps1` and `scripts/pin-forms.psd1`. The shared Markdown check, which
  `.githooks/pre-commit` and `ship-check.ps1` run, now also fails a figure grouped in thousands
  split across a line end, in every tracked `.md`: the rule holds with a line limit or none, and
  neither runs the check with one. The tools repository lifted the rule from section 12 (#662),
  which still holds it for the wrapped files, so a split there fails in both sections. No tracked
  `.md` here held such a split at the move.
- 2026-11-15, #869: every rig mod a `scripts/check-*.ps1` or `scripts/art-probe-lib.ps1` writes,
  and the canary mods of `load-check.ps1` and `name-check.ps1`, declare `base >= 2.1.24` where they
  declared 2.1.23, as the three mods do (ADR 0041's amendment). What each gate asserts is unchanged.
- 2026-11-15, #872: `run-gates.ps1` writes a git-ignored `.gates-running` at the root of the tree
  it watches, holding its process ID and start time, and removes it in a `finally`; the
  `pre-commit` hook, through `.githooks/gates-running.ps1`, refuses a commit while it names a live
  process and lets one through, saying so, when it is gone or its ID is another's. A run stopped
  from outside skips its `finally` and leaves a stale marker. Every stand-in run of its `-SelfTest`
  now also fails on a marker left behind, and two halves are new: `commit-refused-during-run`, a
  stand-in committing in its scratch tree through `.githooks`, and `stale-marker-ignored`. An edit
  with no commit is not refused; #812's fingerprint stays the guard for it.
- 2026-11-15, #874: `ship-check.ps1` section 20 counts the clauses in the root `CLAUDE.md` that
  date something by its ticket, "since #" and a number, case ignored, and fails when there are more
  than its floor, 0, naming each with its line. Its `-SelfTest` halves
  `since-clause-over-floor-caught` and `since-clause-at-floor-passes` prove it in both directions
  on planted documents. The 16 clauses `CLAUDE.md` held at `cbadaca` are in *The clauses moved on
  2026-11-15* above.
- 2026-11-16, #861: the tracked `.claude/settings.json` wires eight session hooks from
  `vendor/grado-factorio-tools/scripts/`, each in its first `.EXAMPLE` form, and `gates.yml`'s
  `pwsh` job runs each one's `-SelfTest -Settings .claude/settings.json`: the download hook, the
  Python heredoc, the backtick substitution, the hanging Bash call (the PowerShell port of
  `tools/refuse-hanging-bash.py`, whose own `--self-test` still runs until #865 deletes it), the
  skipped git hook, the git discard, the mod cache (`-CacheName .mod-cache,.mod-cache-portal`)
  and, at `SessionStart`, the skipped install steps. On this machine all eight passed, in that
  order on 58, 40, 64, 69, 56, 54, 44 and 11 cases.
- 2026-11-16, #862: the commit check reads `commit-scopes.txt` as `-ScopeFile`, in
  `.githooks/commit-msg`, now held against `commit-check.ps1`'s first `.EXAMPLE`, and in
  `gates.yml`; a scope it does not list is rejected, and `test`, used once before, is not listed.
  A new `gates.yml` step fails a file under `.githooks/` whose mode in
  `git ls-files -s .githooks` is not `100755`; `.githooks/gates-running.ps1`, the one that was
  `100644`, is now `100755`.
- 2026-11-16, #863: `.githooks/pre-commit` also runs, from the tools submodule, the Markdown
  check with `-MaxLineLength 100` on the staged wrapped files, `comment-line-check.ps1` on the
  staged scripts, hooks and workflows, and `param-check.ps1`, `variable-case-check.ps1`,
  `help-check.ps1` and `strict-list-check.ps1` on the staged `*.ps1` directly under `scripts/` and
  `.githooks/`. Counted first, with `comment-line-check.ps1 -All -Path
  'scripts/*.ps1,.githooks/*,.github/workflows/*.yml'`: 649 comment lines over 100 in 47 of 57
  files; with `param-check.ps1 scripts`, 13 list parameters never split; with
  `variable-case-check.ps1 scripts`, 5 variables spelt two ways; with `strict-list-check.ps1` on
  the three strict-mode scripts, 2 reads in `probe-hidden-prototypes.ps1`. None was mended
  outside a file the branch stages. `gates.yml` runs `line-cite-check.ps1` with section 7's
  `-Foreign` and floors, `cited-commit-check.ps1` with `$RECORDS`'s pages as `-Exempt`, and the
  Markdown check on seven of the eight wrapped files; the eighth, the pre-PR review's `SKILL.md`,
  holds front matter the shared check does not leave alone, so section 12 still holds it. The
  sections stay until #865. `Find-MissingAssets` and `Stop-LaunchedGame` are the shared ones:
  the copies in `scripts/factorio-lib.ps1` shadowed them and are gone.
- 2026-11-16, #887's review panel: the `pre-commit` width step reads each staged wrapped file as
  staged, written out of the index into the hook's scratch folder with the staged scripts, where
  it read the working tree. Run by hand with `sh .githooks/pre-commit`: a long line staged in
  `CLAUDE.md` with a clean working tree failed, and a short change staged with a long line only on
  disk passed, where the hook before the change refused that commit for the line on disk.
- 2026-11-21, #898: `.githooks/pre-commit` ends each refusal with a line saying the message was
  not saved, since git writes `.git/COMMIT_EDITMSG` after the hook runs and the file still holds
  the last message git wrote there, the previous commit's or one a `commit-msg` hook rejected.
  Run by hand with `sh .githooks/pre-commit` on this branch: a line of 124 characters staged in
  `CLAUDE.md`, a link to no file staged in `docs/agents/domain.md`, and nothing staged while a
  `.gates-running` marker named a live process were each refused with the line; a blank line
  staged in `docs/agents/domain.md` was let through, and printed none.
- 2026-11-21, #896: `ship-check.ps1` section 21 fails a run started beside a file git neither
  tracks nor ignores, naming each path, read before section 1 beside section 16's first
  fingerprint; a modified or staged file passes, as Truls narrowed it on #896, and `*.stackdump`
  is ignored. On this branch, with one file planted at the root, the run printed `FAIL
  zz-untracked-probe.txt is in the tree` and `1 of 239 checks failed.`; with only an uncommitted
  edit to `scripts/ship-check.ps1` it passed, 239 checks. `-SelfTest` passed 29 of 29 halves, and
  with the section's `git ls-files --others` read replaced by an empty list it failed on the
  untracked-file-caught half.
- 2026-11-21, #902: `.githooks/pre-commit` gives the shared comment-line check `tools/*.py` too, so
  a staged tool's `#` lines are held to 100, one inside a docstring included, and no other line of
  a docstring is read (grado-factorio-tools#523).
  Five tools' `#` lines over 100 were rewrapped first. Run by hand with `sh .githooks/pre-commit`:
  a `#` line of 112 characters in words staged in `tools/rewrap.py` was refused, naming the file
  and the rewrap, and one of 32 was let through. Before the change the hook read no file in
  `tools/`, and a line of 120 characters staged there was let through unread; that line was one
  word, which the check exempts as its header says, so the run shows only that the file was not
  read.
- 2026-11-21, #908: `ship-check.ps1` section 12's failure for a long line names the shared
  `markdown-rewrap.ps1 -Path <file> -MaxLineLength 100`, which keeps a code span whole but where
  a flagged line starts inside one, where `tools/rewrap.py` split `gh pr create` on #906; in the
  skill, whose front matter the shared tool rewraps (grado-factorio-tools#496), and for a split
  figure, which it leaves as it is, the failure still names `tools/rewrap.py`. With a line of 118
  characters holding a code span planted at the foot of `docs/agents/plugin-pass.md` and of the
  skill, the run named the shared tool for the first and `tools/rewrap.py` for the second, and the
  shared tool, run as named, kept the span on one line. A line over the width only by a link's
  target or an address, which the shared tool does not count and leaves as it is
  (grado-factorio-tools#526), is told to be broken before the link by hand, or after it where it
  opens the line, or, where the link already stands alone on its line, to give the link a text
  with no space; planted with a 125-character line of that kind, the run said so and the shared
  tool left the line as it was.
- 2026-11-21, #907: `ship-check.ps1` section 22 prints `ship-check: read <key>` on every run,
  the head's tree, a hash of the `Model-Growth:` machines section 19 accepts and `origin/main`'s
  commit, from the values those reads use (`Get-AcceptedGrowth`, `$MAIN_REF`), and
  `-PrintKey` prints it alone, or nothing on a tree that is not clean, where `origin/main` does
  not resolve, on a shallow clone or where a git command it needs fails; step 6 of
  `/pre-pr-review` names a gate's log for it. `-SelfTest` passed 31 of 31 halves, the
  every-history-read-is-keyed and read-key-follows-its-inputs halves among them.
- 2026-11-22, #908, on #911's review panel: section 12 counts a long line with the shared
  `markdown-lib.ps1`'s `Get-CountedLine`, dot-sourced in a child scope as it sets strict mode,
  where it had approximated it and sent a line of two short links, 127 characters and 97 by the
  shared count, to the shared tool; it tests the skill before the link case, so the skill's
  link-only line names `tools/rewrap.py`; a line over the width only by trailing spaces is told
  to remove them, and one holding a code span longer than the width, paired on whole backtick
  runs, to shorten it or fence it. Planted at the head, the two-link line got the link case, a
  line holding a 122-character span its own way out and the skill's link-only line
  `tools/rewrap.py`; a 102-character line of words ending in two spaces took the trailing-space
  branch, probed with section 12's two functions.
- 2026-11-22, #907, on #911's review panel: section 22 reads `origin/main` and HEAD once, as
  `$MAIN_AT` and `$HEAD_AT` through `Get-PinnedMain` and `Get-PinnedHead`, and hands them to
  the key and to sections 17 and 19, each falling back to a name no ref has where it does not
  resolve; it gives no key to a shallow clone, an unborn branch or a submodule edit `ignore=all`
  hides; and `Find-UnkeyedReads` fails every verb but those `$NO_HISTORY_VERBS` lists as reading
  no history, unless `$KEYED_READS` lists it, skipping only an `if ($SelfTest)` clause's own body.
  Step 6 checks the log's `ship-check: read` line against `<name>`. Its two halves now plant six
  unkeyed reads and require no key of the three cases; `-SelfTest` passed 31 of 31 halves. Every
  plain run scans the script's own git commands too, and fails on one the key does not hold
  (Truls, on #907), as `run-gates.ps1` and the workflow run no `-SelfTest`.
- 2026-11-22, #907, on #911's review panel, turns 3 and 4: `Get-ReadKey` gives no key either
  where the pinned head's tree is not the live HEAD's, as a checkout since the pin leaves. The
  read-key-follows-its-inputs half now requires no key of that, of a clone whose `git status`
  fails on an index of forty zero bytes, of a shallow clone checked to be shallow and of an unborn
  branch checked to have `origin/main`; with the live-tree check or the status exit-code check
  removed, the half fails, and `-SelfTest` passed 31 of 31 halves.
- 2026-11-22, #913: the `commit-msg` hook runs `.githooks/dated-line.ps1` after the message check,
  and refuses a commit that changes the code of `ship-check.ps1`, `load-check.ps1`, a
  `check-*.ps1` or `run-gates.ps1`, read by PowerShell's tokenizer with comments and help dropped
  but a `#Requires` line and each parse error kept, where this page gains no line opening
  `- YYYY-MM-DD`, net of any it removes, read past the clone's colour, external-diff and textconv
  settings, and no line of the message opens `Dated-Line: none` with `none` ending at a delimiter.
  A merge is let through unread. Its `-SelfTest` passed 28 of 28 cases, one a commit through a
  copy of the hook, and the workflow's `pwsh` job runs it. Over
  `origin/main`'s last twelve commits it refused the four #911 commits #913 names, three more that
  changed its code, one of them only in three strings of the self-test, and let the one that
  changed comments and help alone pass.
- 2026-12-07, the tools pin moves from `664cbbb` to `a5a905c`, on #865's branch, measured with
  `pin-measure.ps1` and `scripts/pin-forms.psd1`'s 39 forms, the table on #865: two exits
  change, both from 1 to 0. `variable-case-check.ps1` on `bench-reactors.ps1` passes, and
  `warn-skipped-install.ps1 -SelfTest` passes all 24 cases where 4 of 11 failed, because the old
  self-test read this machine's global `core.hooksPath` into its fresh clone. It changes 25 of
  the shared scripts, the session hooks and `pr-body-check.ps1` among them; of the checks the git
  hooks and `ship-check.ps1` run, three change what they fail. The `commit-msg` hook's message
  check and the workflow's `commit-check.ps1` refuse a closing keyword before an issue
  reference, so a commit cites its ticket with `Refs #N`. The Markdown check leaves front
  matter out of its length rule, and `variable-case-check.ps1` no longer reads `$Count` as
  spelt two ways, which refused #865's staging of `bench-reactors.ps1`. Of the session hooks,
  `warn-skipped-install.ps1` names the scope a hooks path was read from, no longer warns of the
  full path to the clone's own `.githooks`, and says when it could not check a path, where it
  said the clone skipped a step; each hook's `-SelfTest -Settings` credits a matcher only for the
  entries that run the command its cases ran, and a script's name only as a whole file name.
  `pr-body-check.ps1` gains `-CheckClosing` (tools `3d40324`), `-MaxLineLength` and `-Fragment`,
  each off unless passed, and the workflow passes none, so its body step fails what it failed.
- 2026-12-07, #865: `ship-check.ps1` loses section 7, line-number citations of our own files,
  and section 17, cited commits `origin/main` does not reach, with section 17's
  unreachable-hash-caught and record-hash-not-read halves, its fixture repository and its
  `Find-UnreachableHashes` row in `$KEYED_READS`; section 7 had no half. The workflow's
  `line-cite-check.ps1` and `cited-commit-check.ps1` steps, wired by #863 with those sections'
  parameters, are now the only place either is checked, and the workflow blocks no merge. A
  cited commit that no ref reaches but a clone still holds, the case #815 had, is checked nowhere:
  the workflow's fresh clone never fetched it, so `cited-commit-check.ps1` passes it there, as its
  header says, and section 17 was what caught it in the clone that made the commit.
  `$tracked` and `$citingCode`, which sections 9 and 10 read, stay where section 7 stood. Sections
  keep their numbers. `run-gates.ps1` and the workflow stop running
  `tools/refuse-hanging-bash.py --self-test`, as the script is deleted with `scripts/dev-launch.ps1`.
- 2026-12-07, #873: `Start-RunReport` in `scripts/factorio-lib.ps1` writes, under a rig's or a
  probe's game version, `Get-FloorLine`'s line against Power's `base >=` floor, which
  `Get-ModFloor` reads from `realistic-fusion-refreshed/info.json`: nothing on the floor, a warning
  naming both off it, and what was missing where the game or the floor was not read. It never
  fails a run. `ship-check.ps1 -SelfTest` gains the game-floor-compared half, which hands in the
  lines and starts no game, and passed 30 of 30 halves. `check-confinement.ps1` on this machine's
  Steam 2.1.25 wrote the warning to its output and its report, and on `D:\factorio-2.1` at 2.1.24
  wrote no floor line.
- 2026-12-08, #873, from #919's panel review: `ship-check.ps1` section 15 holds the floor line
  `Start-RunReport` writes, where it had only held the report's head. `Test-RigReport` plants an
  `info.json` and, in `FACTORIO_EXE`, a script that prints `Version: 2.1.24`, so its stand-in rig
  starts no game; the section runs it off its floor, whose report must hold the warning naming
  both versions, and on it, whose report must hold no floor line, and counts three checks where it
  counted two. Section 15 failed with the line's write disabled, naming the missing warning, and
  with the floor test made never to match, naming the floor line left on the floor.
- 2026-12-08, #873, from #919's panel review: `Get-FloorLine` reads a game's version only where
  its patch ends at a space or the line's end, so `Version: 2.1.24.7` and `Version: 2.1.24junk`
  are not compared rather than read as 2.1.24. The game-floor-compared half gains both, which
  failed on the pattern before, and a line that ends at its patch, which is still read.
- 2026-12-08, #873, from #919's panel review: `Get-FloorLine` says a run read no game version only
  where `Start-RunReport` wrote "not read:" or nothing; a line the game printed in a shape it does
  not take, as `Factorio 2.1.25`, is said to hold no major.minor.patch after "Version:". The
  game-floor-compared half requires that wording of the three lines that are not taken, and
  failed on the message before.
- 2026-12-08, #873, from #919's panel review: `Start-RunReport` reads `info.json` in a `try`, so
  one that is there and cannot be read, locked or a directory of that name, gives "not compared:
  realistic-fusion-refreshed/info.json could not be read" through `Get-FloorLine`'s new
  `-FloorUnread`, where it had ended the run under the rigs' `$ErrorActionPreference = 'Stop'`.
  Section 15 runs its stand-in a third time with a directory named `info.json`, and counts four
  checks; with the read unguarded it failed, its report lacking the stand-in's line, its throw
  and the not-read line, 3 of 235 checks.
- 2026-12-08, #873, from #919's panel review: the game-floor-compared half requires each line not
  compared to be its own reason, word for word, where it had required only "not compared", and
  gains an `info.json` that does not parse and one that cannot be read. Run alone, it failed with
  the no-game reason swapped for the no-floor one, and with `Get-ModFloor`'s `catch` removed,
  both of which the half before passed.
- 2026-12-08, #873, from #919's panel review: section 15's off-floor run requires the whole warning
  line, through "the build they are tested on (ADR 0041).", where it had stopped at the floor's
  number, so a report naming 0.0.10 passed where 0.0.1 was planted. With `Test-RigReport` planting
  `base >= 0.0.10` and expecting 0.0.1, the check before passed and this one fails.
- 2026-12-08, #873, from #919's panel review: `Start-RunReport`'s `Test-Path` on `info.json` moved
  inside the `try` that holds the read, since under `Stop` it throws `PathTooLongException` on a
  path past the length limit. No check holds it: a rig whose root is that long cannot run, and
  shadowing `Test-Path` in a scratch rig did not reach the library's call.
- 2026-12-10, #924: every scratch repository that the self-tests of `ship-check.ps1` and
  `dated-line.ps1` commit in sets `core.hooksPath` to an empty directory of its own, until
  `dated-line.ps1`'s wiring case points it at that repository's copy of `.githooks`, and the git
  helper of `tools/compare-sheets.py --self-test`, which `run-gates.ps1` runs, passes one with `-c`
  to each git command it runs, so a global hooks path the person running them has set no longer
  decides a half; one that refused a `.gitmodules` holding a path under the user profile had
  failed `read-key-follows-its-inputs`. `ship-check.ps1` fails a half whose `git config` of the path
  fails, and the other two fail where the path git reads for their commits, a global one
  included, is not that directory. The self-test of `run-gates.ps1` already committed through
  `-c core.hooksPath`. Shown on this machine with `TEMP` under the profile: `ship-check.ps1
  -SelfTest` failed before and passes 30 of 30 after, and the other two fail with the line that
  sets the path removed.
- 2026-12-24, #927: `run-gates.ps1` and the workflow's tools job run `tools/session-records.py
  --self-test`, which builds a transcript in a temporary directory. It proves that a call standing
  on two lines, a time on only one, is copied with that time, whichever line comes first; that a
  call with no result and a line that is not JSON are said; that a notice is copied once for each
  time it arrived, and one quoted in a tool's output not at all; that a selection matching
  nothing exits 1 and writes no file; that half of a surrogate pair is copied as its escape and a
  byte that is not UTF-8 is said; and that the file's head gives a text that equals the file's name.
  After the review panel it also proves that entries are ordered by the instant and a `--to` on a
  whole second takes that second in; that a line of an unknown shape, a result in other words, an
  entry with no time, a result with no call and an earlier file left standing are said; that an
  error is marked; that a notice counts only where a turn, the queue or an attachment opens with
  it, once where another line repeats it, with the version of any of its lines; and that a name
  of dots is refused.
  After the confirmation of the panel's fixes it proves too that a text that only a call's repeat or
  its name holds chooses the call, and one that runs from one part of a call into another does not;
  that a repeat whose input has its keys in another order is not said to differ, and one with a
  number turned into a string is; that a `--to` ending in `.000` ends there, and the file's head
  gives a `--to` back with the fraction it was given; and that a malformed session, version or text
  is said, in a result, a turn, a queue's line or an attachment. A name that opens with a dot, as
  `.audit`, is proven refused too.
- 2026-12-24, #930: the workflow runs `run-gates.ps1 -SelfTest` in a job of its own, on
  `windows-latest`, so a change that breaks one of its halves is reported on the pull request. #887
  had broken `commit-refused-during-run` on 2026-11-16, and it was first noticed on
  2026-12-07, in a run by hand (#923). No other gate's `-SelfTest` runs there, and
  `run-gates.ps1` still runs none.
- 2026-12-24, #932: `run-gates.ps1 -SelfTest` runs the two halves that commit through `.githooks`
  once more with `MSYS_NO_PATHCONV=1` set, as `commit-refused-no-pathconv` and
  `stale-marker-no-pathconv`. With `pwd -W` in either hook put back to `pwd`, `pwsh` is handed a path
  in the shell's own form, `/c/...` for one, unconverted, which it cannot read, and the self-test
  stops at one of the two: at the first for `pre-commit`, at the second for `commit-msg`, which a
  refused commit never reaches.
- 2026-12-25, #930: the check of a pull request's body runs from a workflow file of its own,
  `pr-body.yml`, and `gates.yml` no longer starts on a body-only edit. Such a run skipped each
  of its jobs, and the pull request's checks list showed "skipping" over the results, as #941's did.
  A changed base, which is the same event, has `pr-body.yml` call `gates.yml`.
- 2026-12-25, #932: `stale-marker-ignored` and `stale-marker-no-pathconv` also require the line
  `dated-line.ps1` prints, so a `commit-msg` that no longer runs that check fails both.
- 2026-12-25, #932: each no-pathconv half first has Git's shell hand `git` a `/c/...` path, and
  fails unless it arrives unconverted, so a variable that is not in effect is no pass.
- 2026-12-25, #932: `commit-refused-during-run` and `stale-marker-ignored` run with
  `MSYS_NO_PATHCONV` cleared, whatever the shell that started the self-test had set, and on
  Windows fail unless the same path arrives converted.
- 2026-12-25, #932: the check of that path in all four halves also fails where the `git` that prints
  it does. In the two that ask for a converted path, its error had passed for one.
- 2026-12-30, the tools pin moves from `a5a905c` to `48eb7f5`, #950, measured with `pin-measure.ps1`
  on `main` at `ee294bc`, the table in #950's pull request: of 40 rows, four exits change, each from
  0 to 1. They are the `-SelfTest -Settings` of `ask-before-download.ps1`,
  `refuse-python-heredoc.ps1`, `refuse-hanging-bash.ps1` and `refuse-cd-into-mod-cache.ps1`, which
  at the new pin fail on the `case` lines `main` had in `.claude/settings.json`. The move's commit
  copies the new lines from the scripts, and all eight session hooks pass on it. The lines start a
  hook for a name in capitals too, all but `gh release download`'s, and
  `refuse-cd-into-mod-cache.ps1` guards the shared mod store beside the two caches.
  Under the Bash tool `refuse-git-discard.ps1` reads a `/c/...` path as `C:/...`, so it checks a
  command that begins with a `cd` to one, which it let through as not checked, and it judges a git
  call after `!`, a shell keyword such as `time`, or a leading redirection. It also judges one after
  a `cd` that may not run, at each place it may run. The old script let all but the first of these
  through in silence. The other way, a git call after a move it cannot follow is now let through as
  NOT checked, where the old script did not read the move, or read it as made, and refused the call.
  Such a move is a `popd` with no `pushd` before it, or, under the Bash tool alone, `Set-Location`,
  `CD`, or a `cd` behind a keyword, as in `if false; then cd <dir>; fi; git checkout -- f`; the
  script's header has the rest.
  Of what the gates and git hooks run, `commit-check.ps1` and `pr-body-check.ps1` also refuse an
  invisible format character, and the harness throws on a mod link whose folder is gone, where the
  mod would have been left out of the load. `scripts/pin-forms.psd1` gains the self-tests of
  `get-dump.ps1` and `dev-launch.ps1`, which pass at both pins.
- 2026-12-31, #936: `name-check.ps1` stops on a set that holds a mod link whose folder is gone, and
  names the link and where it led. It had left the mod out and could pass without it. The listing is
  `Get-SetMods` in `scripts/factorio-lib.ps1`, which four probes share, and the refusal is the
  harness's `Get-HarnessMods`, as in `load-check.ps1`. No gate's `-SelfTest` proves it: #936's pull
  request has the runs, before and after. The mod cache hook is now wired with
  `-CacheName .mod-cache`, since `.mod-cache-portal` is gone.
