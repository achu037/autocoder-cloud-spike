# D-004 — Every host runs the spike's Python through `tools/py`, the first 3.11+ interpreter on PATH

- **Date:** 2026-11-30
- **Decided by:** human (planning conversation)
- **Status:** accepted
- **Triggered by:** amendment request — "fix the interpreter mismatch in the spike and finish #9" — after supervisor run 20261130T190755-66238, in which five of six first reviews came back blocking for one reason: the independent review runs on the Mac, whose `python3` is 3.9.6, while the cloud sessions (3.11.18) and CI (3.12.3) built and tested the same code green
- **Contracts amended:** C-01 (Shape: `commands.test`, `test_verbose`, `format` and `presubmit` run through `tools/py`; `tools/py` itself; the matching allow rules; `tests:` pins the 3.11 floor), C-02 (Rules: the filesystem exemption names `spike.wordcount.main`, `spike.linecount.main` and `spike.charcount.main`; `tests:` run through `tools/py`; the registry's open question SPEC Q1 is closed — Shape unchanged)
- **Deprecates:** none
- **Accepts breaking change:** no — C-01's Shape changes, but no issue, open or closed, has ever declared C-01 (its fan-out has been 0 since birth), so there is no consumer to carry through expand → migrate → contract; C-02's Shape does not change
- **Issues affected:** #9 (un-parked: `backlog` removed, PR #13 given a new head that carries this commit), #15, #16, #17 (planning notes landed here and closed)
- **Hypothesis:** the next supervisor run reviews PR #13's new head clean at its first review and merges it with no review-fix session, and no review in this repository is ever again red for a reason the diff cannot fix
- **How we will know:** the run's line in `.autocoder/state/metrics.jsonl` — `reviewer_fp_rate` 0 (0.2 in run 20261130T190755-66238) and no `autocoder:review-fix` marker on #9 after this date; PR #13 merged with one `autocoder:review` marker on its new head
- **Review by:** 2026-12-14

## Question

The code was right and the reviews were red: the review host read the contract-signed `main(argv: list[str] | None = None)` on a Python that cannot import it and printed test ids in a form the verify steps do not name. Where should the knowledge "this project's Python is 3.11 or later" live so that every host — the cloud VM, CI and the supervisor's review host — runs the suite on the same floor, and a host below it says so instead of producing a verdict?

## Context

Run 20261130T190755-66238 merged five features. Four of the five blocking reviews were "fixed" by a cloud fixer adding `from __future__ import annotations` — a line PLAN §2.1 never asked for, to satisfy an interpreter the plan never named. On PR #13 the reviewer itself advised re-running on 3.11 "rather than changing the diff"; both fix sessions took that literally, pushed nothing, and the standing delegation (D-092) parked #9. Three planning notes (#15, #16, #17) asked for a written floor, at three different values (3.10, 3.11, 3.11); 3.11 is right, because the dotted test ids the verify steps name are printed only from 3.11 (SPEC Q1). The parent's first proposal — write `python3.11` into the commands — would have moved the mismatch rather than removed it: GitHub's `ubuntu-latest` has no `python3.11` on PATH (its `python3` is 3.12.3; 3.11 is in the toolcache only, behind `actions/setup-python`, which the scaffolded workflow does not use), and the cloud VM has only ever been seen as `python3`. The only host with the wrong `python3` is the Mac, where `/opt/homebrew/bin/python3.11` exists beside `/usr/bin/python3` 3.9.6.

## Options considered

| Option | For | Against |
|---|---|---|
| A. A `tools/py` shim — a `#!/bin/sh` that execs the first of `python3`, `python3.11`–`python3.14` on PATH whose `sys.version_info >= (3, 11)`, else exits 1 naming the floor; every command runs through it (chosen) | One knower of the floor; works unchanged on all three hosts, because each host's own default is tried first; the floor is enforced, not merely documented — a host below it produces no verdict at all; the allow rules can name the commands | One more file under `tools/`; the commands read `tools/py` where they read `python3`, in the config, both `tests:` blocks, PLAN §5, F-06 and CLAUDE.md |
| B. An inline fallback in each command, `$(command -v python3.11 \|\| command -v python3) -m unittest …` | No new file | Four unreadable commands; no allow rule can name them; no floor check — a host with neither binary at 3.11+ runs the suite anyway |
| C. Pin `python3.11` by name and add `actions/setup-python` to the workflow | The parent's first reading | Breaks the C-01 rule that the workflow is the template unedited; the cloud VM's binary name stays a gamble; the knowledge of the floor is split between the config and the workflow |
| D. Change nothing in the repository — put a 3.11+ `python3` first on the Mac's PATH, land only the notes | Cheapest | The floor lives in one machine's shell setup, invisible to the repository; a second review host repeats the run |

## Decision

> 1. **`tools/py` is this project's Python.** It is a `#!/bin/sh` script, mode 755, that tries `python3`, `python3.11`, `python3.12`, `python3.13`, `python3.14` in that order and `exec`s the first on PATH whose `sys.version_info >= (3, 11)`, passing its arguments through; when none qualifies it prints one line on stderr naming PLAN §5's floor and exits 1. It carries `# C-01`.
> 2. **No command runs bare `python3`.** `commands.test`, `commands.test_verbose`, `commands.format` and `commands.presubmit` run `tools/py` where they ran `python3`; so do C-01's and C-02's `tests:` blocks, F-06's `command`, PLAN §5's command list and CLAUDE.md's build-and-test lines. The product's own command line, `python3 -m spike.<module> <argument>`, is unchanged — it is C-02's usage line, not a host command.
> 3. **The floor is written and pinned.** PLAN §5 gains an **Interpreter floor** bullet — Python 3.11 or later on every host that runs `commands.*`, why (§2.1's signature, SPEC Q1's ids), and that a suite run below it is not evidence for any verify step; C-01's `tests:` gains `tools/py -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)'`; the synopsis's House rules gain the one-line form.
> 4. **`from __future__ import annotations` is permitted, never required.** The four modules that carry it from the fixers stay as they are; `spike/shout.py`, which does not, is correct too. No feature is filed to add or remove it.
> 5. **The three planning notes land as one text each.** C-02's Rules and PLAN §4 name the three file-reading `main`s (#16, #17); PLAN §5's floor is 3.11 (#15 said 3.10, #16 and #17 said 3.11). #15, #16 and #17 are closed by this record.
> 6. **#9 is un-parked and PR #13 gets a new head.** `backlog` comes off #9; planning merges `main` — this commit included — into `feature/9-charcount` and pushes, so the PR's head carries `tools/py` and the review runs on 3.11. The supervisor does not dispatch a feature whose PR is open and will not fix a head whose fix grants are spent, so without the new head #9 would sit until a human acted. The diff at `0ade601` is unchanged and correct; the two fix sessions were right to push nothing. SPEC Q1 is answered: the cloud VM runs 3.11.18.
> 7. **Nothing in the harness changes here.** Two gaps the run showed — a reviewer on a different interpreter from the sessions it judges, and an environment-only finding routed to a fixer that can only change the diff — are the harness's, filed on achu037/autocoder-harness, not this repository's.

## Rationale

The spike measures the harness, and a review that is red for the host's interpreter measures nothing. The knowledge "which Python" is a project fact, so it belongs in the project — in exactly one place, where the config, the Stop gate, the review and CI all read it — and not in a shell profile (D) or split across a config and a workflow (C). Trying each host's own `python3` first means the two hosts that were already right change nothing in practice, while the one that was wrong falls through to its 3.11; and failing loudly below the floor turns "a suite run on an older interpreter is not evidence" from a sentence in a plan into something a host cannot do. B would have done most of this with less, but a command no allow rule can name and no reader can scan is a cost paid on every session.

## Consequences

- **Contract changes:** C-01's Shape lists `tools/py`, the four commands through it and the eight allow rules; its Rules open with the floor; its `tests:` pin the floor (D-039). C-02's Rules name `spike.wordcount.main`, `spike.linecount.main` and `spike.charcount.main` as the filesystem readers; its `tests:` run through `tools/py`; its registry row's open question is closed.
- **Plan changes:** §1 (the discovery command and the diagram's last line), §2.3 (Owns and Public surface gain `tools/py`), §4 (the unreadable-file error names the three `main`s), §5 (Test command, the new Interpreter floor bullet, the command list).
- **Synopsis changes:** one House rule — the suite and the checks run through `tools/py`, never bare `python3`; output from an older interpreter is not evidence (50 lines of 80).
- **Scope changes:** none.
- **Blocks lifted:** none pending — #9 was parked under D-092, not soft-blocked; `backlog` is removed and PR #13 re-enters the review path on its new head.
- **New work:** none. #15, #16, #17 closed as landed.
- **New check:** C-01's `tests:` pin `tools/py -c '… >= (3, 11) …'`, run at Stop for every session touching the configuration, and `tools/py` itself refuses a host below the floor on every command. Could a check have caught the original failure? In this repository, no — the floor was never written, and a check cannot pin an unstated requirement; the review's own suite run was the check, and it fired. The missing checks are the harness's: that a reviewer and the sessions it judges run the same toolchain, and that a finding the diff cannot fix is routed to a human or planning rather than a fixer — filed on achu037/autocoder-harness.

## What would change this

A cloud VM or CI image whose `python3` drops below 3.11 — `tools/py` would fall through to a versioned name or fail loudly, and the run would show it at the Stop gate rather than at review. A harness release that gives every project an interpreter setting of its own would make `tools/py` redundant; a later planning pass would then move the four commands back and delete it. A spike that is archived (SCOPE) makes all of this moot.

## Supersedes

Nothing. D-003 stands — this record closes the open question (SPEC Q1) that D-003's run answered, and settles the interpreter D-003's hypothesis was measured on.
