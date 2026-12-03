# D-006 — Round 8 of #350: two features so the launcher route's cost marker is read as priced (harness D-127), and the ladder's cap written back

- **Date:** 2026-12-02
- **Decided by:** human (planning conversation)
- **Status:** accepted
- **Triggered by:** amendment request — "test it with a live cloud run": the harness fix achu037/autocoder-harness D-127 (#618, PR #619, plugin clone at 6c694ae), whose hypothesis is that the next cloud round prices every delivered session; the spike has no open feature to run, so it needs new work
- **Contracts amended:** C-02 (Shape: two more capability modules, `spike.lastword` and `spike.capitalize`, additive — D-003's precedent, `tests:` unchanged; Rules: the file-reading `main`s named in full — planning notes #72/#73 landed), C-01 (Shape: `concurrency.max_cloud_sessions: 8` — the ladder's last clean rung, written back as D-005 point 5 promised; Rules: the operator's exception for that key closes with the ladder; `tests:` pin the cap)
- **Deprecates:** none
- **Accepts breaking change:** no — C-02 gains two modules and loses nothing, as D-003 and D-005 did; C-01's Shape catches up with the file's value, which no issue has ever declared (fan-out 0 since birth)
- **Issues affected:** #74 (CAP-32) and #75 (CAP-33), new, unblocked, tier light, size S; #72 and #73 closed as landed; #47 untouched, still parked
- **Hypothesis:** one supervisor run dispatches both features to the launcher at once (cap 8, no gate) and prices both: `.autocoder/state/runs/<run>.json` shows `totals.unpriced_sessions` 0, `per_feature[].model` set for both and `totals.dollars` including their markers' `cost_usd`; `.autocoder/state/usage.json` carries a reading with `source: cloud#N`; the supervisor's run log has no `no cost marker within 10m of delivery — unpriced` line; each cloud handle ends at the poll that sees the marker, so neither delivered session holds its slot for the ten-minute grace round 7 paid — the pair's `dispatch_to_pr_h` is in line with round 7b's 0.02 h and its merges are not ten minutes behind their PRs
- **How we will know:** the run record and run log of this run; the two `autocoder:cost` markers on #74 and #75 (`five_hour=none@none` or a reading, either now readable); the run's line in `.autocoder/state/metrics.jsonl`, whose `cost.dollars` now counts the cloud sessions; the result posted on achu037/autocoder-harness#350 beside round 7's
- **Review by:** 2026-12-21, with D-005

## Question

What does the spike need so that harness D-127 — the supervisor reading the launcher's cost marker as it is actually written — can be observed on a live cloud run, when every feature in scope is already merged?

## Context

Round 7 (D-005) ran 25 cloud sessions on the launcher route and all three rungs of the ladder came back clean (`cloud_did_not_run` 0 at 4, 6 and 8), but every session was unpriced: the launcher wrote `five_hour=none@none` for an absent window and the supervisor's reader rejected it, so `totals.unpriced_sessions` was 8/8/8, every `per_feature[].model` was null, `usage.json` holds no `cloud#N` reading, and each delivered session held its cloud slot for the full `cloud.cost_grace_ms` before the supervisor gave up on the marker. Harness D-127 made the reader take `none@none` as an absent window; the plugin clone the supervisor runs from has it (6c694ae), the launcher is unchanged (the account plugin is 1.61.0, which is fine — the writer was never wrong). D-127's hypothesis names what the next cloud round should show, and this repository is where cloud rounds run. Nothing is open to run: #18 and #22–#45 are merged. PLAN §7 reserves exactly this case — more capabilities only when a harness check needs a fresh issue. `METRICS:` says the round-7b features took 0.02 h from dispatch to PR with zero retries, so two S-sized light features in the same shape are right; two, because the reading we want is per session and the cap is 8, so two fire together and neither waits for a slot. The ladder also left `max_cloud_sessions: 8` in the file with C-01's Shape still saying 4; D-005 point 5 said the final cap is a planning edit.

## Options considered

| Option | For | Against |
|---|---|---|
| A. Two new `<text>` capabilities (CAP-32 `spike.lastword`, CAP-33 `spike.capitalize`), tier light, unblocked, in C-02's shape; C-01's Shape catches up to the cap of 8 with a `tests:` pin (chosen) | Like-for-like with round 7b's unpriced sessions — same tier, same shape, same route — so the only variable is the reader; two sessions at once read the slot release as well as the price; one record, one run, no config change | Two more throwaway modules; the scope line is re-described again |
| B. Re-open one merged round-7 issue and rerun it | No new capability | A closed, merged feature re-dispatched builds against a branch that already landed; the supervisor's history for that issue carries two deliveries; nothing in the records allows it |
| C. One feature only | Smaller | Reads the price but not whether two concurrent handles both end at the marker rather than the grace, which is the slot-holding half of D-127's finding |
| D. Adopt #47 (the heartbeat test's repetition) as a `full`-tier design-debt feature for the run | Pays debt while measuring | Different tier and a different file shape from round 7, so the reading is no longer like-for-like; `budget.design_share` is 0 here; it can be a later pass |

## Decision

> 1. **CAP-32 `spike.lastword` and CAP-33 `spike.capitalize` join SCOPE**, each a pure function and a `main` in its own module with its own test module, in C-02's `<text>` shape (0/2): `last_word(text) -> str` is the last whitespace-separated word of `text`, `""` when there are none; `capitalize(text) -> str` is `text.capitalize()`. PLAN §2.1's table signs both. Tier light, size S, `touches: [C-02]`, unblocked — their supervisor run is round 8 of achu037/autocoder-harness#350, and they run together (#74, #75).
> 2. **C-01's Shape says `concurrency.max_cloud_sessions: 8`** — round 7b's last clean rung, written back as D-005 point 5 promised; the operator's exception for the key ends with the ladder, and C-01's `tests:` pin the value. No file changes: `.autocoder/config.yml` has held 8 since the rung.
> 3. **Planning notes #72 and #73 land**: C-02's Rules and PLAN §4 and §5 name all ten file-reading `main`s, not three. Both issues close citing this record.
> 4. **Nothing in the harness changes here.** The run's readings are posted on achu037/autocoder-harness#350; if a session is still unpriced with a well-formed marker on its issue, that is a harness finding against D-127, filed there.

## Rationale

The spike measures the harness, so the features are vehicles and the measurement decides their shape: D-127's hypothesis is about the reader, so the writer, the tier and the route are held constant against round 7b and only the reader differs. Two features rather than one because D-127's finding had two halves — the price and the slot held for the grace — and the second is only visible when a session's slot release matters to another. The cap write-back is housekeeping D-005 scheduled for "the last clean rung", which was 8.

## Consequences

- **Contract changes:** C-02's Shape lists `lastword` and `capitalize` among the `<text>` modules; its Rules name the ten file-reading `main`s (#72). C-01's Shape says `max_cloud_sessions: 8` with the ladder's history in its note; its Rules drop the operator's exception; its `tests:` gain one `awk` pin.
- **Plan changes:** §0 (cost row: priced since D-127/D-006), §1 (diagram line CAP-8–CAP-33), §2.1 (Owns: thirty-three; two table rows), §2.3 (the cap's value), §4 (Concurrency: the ladder's result and the cap; Errors: the ten `main`s — #72), §5 (Fixtures — #72), §6 (step 5), §7 (D-006 added to the precedent list).
- **Synopsis changes:** the description says thirty-three capabilities and names round 8; no invariant changes.
- **Scope changes:** CAP-32, CAP-33 in, `Since: D-006`; "beyond CAP-1–CAP-31" re-described as beyond CAP-1–CAP-33. No capability moved out.
- **Fitness changes:** F-04 gains `spike.lastword -> spike` and `spike.capitalize -> spike`. No function added or retired.
- **Blocks lifted:** none pending.
- **New work:** #74 and #75. Operator step: `/autocoder-harness:run` once, no config change; read `.autocoder/state/runs/<run>.json`, `usage.json`, the run log and the two markers; post on #350.
- **New check:** none here — the check this round exercises is harness D-127's own round-trip test (`tests/test_cloud_launch.py` there). C-01's new pin refuses a configuration whose cap drifts from the recorded 8 without a record.

## What would change this

A run whose record still shows `unpriced_sessions > 0` for a session whose issue carries a well-formed marker — a harness finding against D-127, filed on achu037/autocoder-harness, not a change here. A reading of `cloud_did_not_run > 0` at 8 on a run of two would say the account's ceiling moved; the cap is then re-recorded. A spike that is archived (SCOPE) makes all of this moot.

## Supersedes

Nothing. D-005 stands; this record closes its point 5 (the cap write-back) and uses the launcher route it set up for one more round.
