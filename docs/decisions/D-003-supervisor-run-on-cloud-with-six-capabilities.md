# D-003 — The spike grows four more capabilities and the supervisor runs them on the cloud backend, side by side

- **Date:** 2026-11-30
- **Decided by:** human (planning conversation)
- **Status:** accepted
- **Triggered by:** amendment request — "give autocoder-harness a small dummy coding project to complete on cloud sessions to test 1) cloud sessions work 100%, 2) supervisor runs without issue, 3) all the orchestration/coordination between agents work, 4) harness is able to run multiple agents on different features at the same time"
- **Contracts amended:** C-01 (Shape: `sessions.backend: cloud`, `cloud.triggers.fixer`, `concurrency`, `budget.max_sessions_per_run`; `tests:` pins the backend), C-02 (Shape: four more capability modules; additive)
- **Deprecates:** none
- **Accepts breaking change:** no — C-02 gains modules and loses nothing; #2 and #3 build against the same Shape they were stamped on, and no closed issue was built against either contract
- **Issues affected:** #2, #3 (unchanged bodies; now dispatched and reviewed by the supervisor), #6, #7, #8, #9 (new)
- **Hypothesis:** one watched `/autocoder-harness:run` on the cloud backend merges all six features' PRs without a fire by hand, and at some tick two or more of them are cloud work sessions in flight at once
- **How we will know:** `.autocoder/state/supervisor.json` `running[]` shows two entries with `cloud: true` at the same time, or `.autocoder/state/runs/<run>.json` `per_feature` start/end intervals overlap for two features; the six PRs show the supervisor's review verdict and merge; the first line of `.autocoder/state/metrics.jsonl` reports zero `fix_by_hand` and `escalations_per_contract` for C-02 unchanged from D-002's two
- **Review by:** 2026-12-14

## Question

Should the spike, which was born to be fired by hand with `cloud_fire.py`, also carry enough independent work for a supervisor run on the cloud backend to show that the supervisor, the cloud sessions, the review and merge pipeline and concurrent dispatch all work together — and if so, what changes in scope, configuration and contracts?

## Context

Rounds 4–6 of achu037/autocoder-harness#350 passed all twelve checks: a cloud work session can claim, build test-first, hold the guards and open a PR (#2's PR #5, CI green), and a stopped session leaves a claim and a half-built branch (#3's `feature/3-wordcount`). Every one of those fires was by hand. What has not been seen is the supervisor doing it: taking the lock, firing, reading the claim and the PR from GitHub, reviewing locally, fixing on a cloud fixer, merging — and doing it for two features at the same time. The spike has exactly two capabilities and both declare C-02, so under `concurrency.max_per_contract: 1` they could never run together, and SCOPE rules the supervisor out. The project is the right place to see this because it is the one repository where a failure costs nothing.

## Options considered

| Option | For | Against |
|---|---|---|
| A. Four more capabilities in the same shape as CAP-1/CAP-2, each its own file pair; `sessions.backend: cloud`; C-02 uncounted for the per-contract cap; `max_sessions: 3`; the work task doubles as the fixer (chosen) | Six features with disjoint files is the smallest queue that can show two in flight while reviews run; D-112 is exactly for a contract every feature declares; nothing new is built in the harness | Six trivial PRs and their reviews cost cloud and Opus usage for code nobody keeps |
| B. Raise `max_per_contract` to 2 instead of uncounting C-02 | One number | Semantically wrong — it says two features may share a contract's files at once, which the spike's features do not; D-112 chose the uncounted list over this for the harness itself |
| C. Run the supervisor on the local backend first, then cloud | Separates variables | The local backend has run hundreds of sessions on the harness itself; it is the cloud path that has never run under the supervisor |
| D. Keep the spike at two features and run #2's review and #3's resume only | Nothing new to file | Two features cannot show concurrency once #2's PR is merely reviewed; the fourth requirement goes unmeasured |

## Decision

> 1. **Four capabilities join SCOPE** — CAP-3 `spike.reverse`, CAP-4 `spike.shout`, CAP-5 `spike.linecount`, CAP-6 `spike.charcount` — each a pure function and a `main(argv) -> int` in its own module with its own test module, in exactly C-02's Shape; two take a text argument (exit 0/2) and two read a file (exit 0/2/1), so both of C-02's error paths are built again. Issues #6–#9, `touches: [C-02]`, `Satisfies: CAP-N`, size S, tier light. "Running the supervisor against this repository" leaves the out-of-scope list; "any feature beyond CAP-1 and CAP-2" becomes "beyond CAP-1–CAP-6".
> 2. **The supervisor runs this repository on the cloud backend.** `.autocoder/config.yml`: `sessions.backend: cloud`; `cloud.triggers.fixer` is the work task's trigger id — the work task's prompt already handles `fix-ci`, `fix-review` and `resolve-conflict` from the payload's `mode=` — and the operator stores the same token under keychain account `fixer`; `concurrency: {max_sessions: 3, max_per_contract: 1, uncounted_contracts: ["C-02"]}` (harness D-112 — C-02 is the contract every feature declares, so counting it would serialise the queue; three slots let two cloud work sessions run while one local review runs); `budget.max_sessions_per_run: 24` (five work sessions, one or two retries, six reviews, a few fixes). C-01's `tests:` gains a pin on `sessions.backend: cloud` beside the one on `always_on.enabled`.
> 3. **F-04 names every capability module**: `spike.<module> -> spike` for each of the six — a module may import nothing under `spike` but itself.
> 4. **Nothing in the harness changes.** This record is about the spike's scope and configuration only; whatever the run shows about the harness is filed on achu037/autocoder-harness.

## Rationale

The spike measures the harness, not the code, and the question has moved from "can one cloud session run the harness" to "can the supervisor run the harness on cloud sessions". That needs more work than two features and a scheduling configuration that lets disjoint features run together. The uncounted list is the harness's own answer to a universal contract (D-112), and the four new capabilities are deliberately shaped like the two that already passed, so a failure in the run is a harness failure and not a specification one. Reusing the work task as the fixer is a configuration fact, not a design: the payload names the mode and the prompt branches on it.

## Consequences

- **Contract changes:** C-01's Shape records the new config values and its `tests:` pins the backend (harness D-039). C-02's Shape lists six modules and six usage lines; its existing `tests:` run the whole suite, so the added modules are pinned without a `tests:` change (D-002's precedent).
- **Plan changes:** §0 rows for structure, operability and cost; §1 diagram; §2.1 public surface (four signatures); §2.3 public surface (the supervisor's keys); §4 a "Concurrency" policy; §5 fixtures; §6 step 3; §7.
- **Synopsis changes:** the description says six capabilities and the supervisor; no invariant changes.
- **Scope changes:** CAP-3–CAP-6 in; the supervisor in; "beyond CAP-1 and CAP-2" re-described.
- **Blocks lifted:** none pending. #2's leftover `in-progress` and assignee from the by-hand fires are released by hand before the run, so the supervisor neither pages `foreign-lock` for it nor skips its PR.
- **New work:** #6–#9. #3 resumes from its pushed `feature/3-wordcount`; #2's PR #5 is reviewed and merged by the run.
- **New check:** none, because nothing failed — this is the run that will show whether a check is missing.

## What would change this

A run that shows the cloud fixer cannot be the work task — the payload's `mode=` not reaching the prompt, or the fixer needing an environment setting the work task lacks — sends `cloud.triggers.fixer` back to its own task. A spike that is archived (SCOPE) makes all of this moot.

## Supersedes

Nothing. D-001 and D-002 stand; this record widens the scope they resolved escalations within.
