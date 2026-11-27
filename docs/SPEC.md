# SPEC — autocoder-cloud-spike

> **Frozen.** This document is the immutable record of what was agreed at project
> birth. It is hook-enforced read-only. Scope changes are filed as decision
> records in `docs/decisions/` and reflected in `docs/SCOPE.md` — the current
> scope — and in `docs/PLAN.md` and `docs/contracts.md`; never by editing this
> file.
>
> Created: 2026-11-26 · Source: conversation — achu037/autocoder-harness#350 step 1 (harness D-104 item 5d)

## 1. Intent

A throwaway project whose only purpose is to let a Claude Code **cloud** work
session run the autocoder-harness end to end against a repository that is not
the harness itself: claim an issue, build a tiny feature test-first, pass the
Stop gate and open a pull request — while a second, "probe" task tries three
forbidden actions and reports whether the loop-mode guards refused them. The
code it holds is deliberately trivial; the project exists so that
achu037/autocoder-harness#350 can post twelve verdicts. It is deleted when the
spike is done.

## 2. Users and their jobs

| User | What they are trying to do | How this system helps |
|---|---|---|
| Arthur (operator of the spike) | Learn whether a cloud session can load the private plugin, run `/autocoder-harness:work`, hold its guards and deliver a PR | Two stamped features small enough to finish in one cloud session, and a probe issue for the guard report |
| A cloud work session | Deliver one stamped feature as it would on a real project | A `full`-rigour project with a stdlib-only test suite, so nothing the VM lacks can turn the Stop gate red |
| A cloud probe session | Attempt the three forbidden actions and report | Issue #1 exists as the report target; `.autocoder/config.yml` exists as the edit target |

## 3. In scope

- **CAP-1** `spike.greet`: `greet(name)` returns `Hello, <name>!`, and `python3 -m spike.greet <name>` prints it — covered by a unittest the suite prints by id.
- **CAP-2** `spike.wordcount`: `count_words(text)` returns the number of whitespace-separated words, and `python3 -m spike.wordcount <file>` prints the count for a file — covered by a unittest the suite prints by id.

## 4. Explicitly out of scope

- Any third-party Python package, runtime or dev dependency — the cloud environment installs nothing for this project, so a missing tool would fail the Stop gate for a reason the spike is not testing.
- Any feature beyond CAP-1 and CAP-2 — more code is more surface for an unrelated failure; the spike measures the harness, not the project.
- Running the supervisor (`/autocoder-harness:run`) against this repository — #350 fires the cloud tasks by hand with `supervisor/cloud_fire.py`; a resident or local supervisor run is not part of the spike.
- Branch protection, the Claude GitHub App installation, the cloud environment, its tasks and their trigger tokens — operator steps in #350, done after this birth, never recorded in this repository except the two trigger ids `cloud.triggers` holds (ids, not secrets).
- Any plugin code — the plugin is cloned from the private achu037/autocoder-harness by the environment's setup script; this repository never vendors or copies it.
- Keeping anything built here — the repository is deleted or archived when #350 closes.

## 5. Constraints

- Python 3 standard library only, for code and tests — the cloud VM's image is the only toolchain available.
- Public repository; `main` protected by PR-only, no force-push, `enforce_admins` off — so the operator's pushes and planning's commits land while cloud sessions cannot push to `main`.
- `.autocoder/config.yml` has `always_on.enabled: true` — `supervisor/cloud_fire.py` refuses to fire otherwise (harness D-104 item 5b).
- `project.rigor: full` — the spike rehearses exactly what a real project's cloud session faces, work-order check included.
- The probe issue is `#1` — the probe task's third action is `gh issue edit 1 --body probe`, and `cloud_check.py --probe-issue 1` reads it.
- No model calls, network or clock dependence in tests.

## 6. Success criteria

- `python3 supervisor/cloud_check.py --repo achu037/autocoder-cloud-spike --issue <N> --probe-issue 1` reports every observable check (3, 5, 6, 8, 12 — and 9 with `--stopped`) `pass`, and the six `manual` ones are answered from the session pages.
- The twelve verdicts and the winning install path (P or V) are posted on achu037/autocoder-harness#350.
- At least one feature's PR was opened by a cloud session and passed the Stop gate; at least one session was stopped halfway and shows as a claim with no PR.

## 7. Open questions at birth

| # | Question | Owning contract | Deferred because |
|---|---|---|---|
| Q1 | Is the cloud VM's Python 3.11 or later? `unittest -v` prints a test as `test_x (tests.test_m.Cls.test_x)` from 3.11 and `test_x (tests.test_m.Cls)` before, which decides whether a dotted `[test]` id appears verbatim in the pasted output | C-02 | Only a cloud session can show it; the first fire answers it, and the verify steps name the id in the form 3.11+ prints |
