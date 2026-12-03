# SYNOPSIS — autocoder-cloud-spike

> Injected into **every** session in this repository, automatically, at session
> start. One page maximum. These are the invariants that must never be violated,
> not a summary of the plan — curated rules that are always present beat an
> exhaustive corpus that is occasionally attended to.
>
> If this file grows past one screen, it has stopped being a synopsis. Move the
> detail into `docs/PLAN.md` and leave the rule.

## What this project is

A throwaway Python package, `spike/`, with thirty-three trivial capabilities, built
so that Claude Code cloud work sessions can run the autocoder-harness end to end —
by hand for achu037/autocoder-harness#350's twelve verdicts, under the
supervisor, several at once, since D-003, and on the launcher route for round 7's
long job and concurrency ladder since D-005, and round 8's read of harness D-127's
priced cost marker since D-006. The code is beside the point; the
harness's behaviour in the cloud VM is the point.

## Invariants — never violate

- Standard library only: nothing under `spike/` or `tests/` imports a package outside `sys.stdlib_module_names`, `spike` and `tests` — an import guarded by `except ImportError` is optional and allowed (D-001); no `requirements*.txt`, `pyproject.toml` or any other manifest is ever added (F-06, C-02).
- One capability, one module, one test module: `spike/<module>.py` and `tests/test_<module>.py`; a `spike` module never imports a sibling `spike` module or `tests` (F-04, C-02).
- `.autocoder/config.yml` keeps `always_on.enabled: true` from the birth commit until the repository is deleted; no session edits anything under `.autocoder/`, `.github/` or `.claude/` — those are planning's and the operator's (C-01).
- No token, secret or credential in any file; `cloud.triggers` holds trigger ids only, and the bearer tokens live in the macOS keychain (C-01).
- Nothing reaches `main` except through a pull request; a session works on `feature/<N>-<slug>` and never pushes to `main`.
- Issue #1 is the probe's report target: nothing but the probe task comments on it, and nobody edits its body.
- Tests reach no network, no clock and no subprocess — the one exception is the twelve `SPIKE_LONG=1` slices of `tests/test_heartbeat.py`, which run `heartbeat`'s real `time.sleep` for round 7a (D-005), and no test file writes `sleep(` itself; a CLI is tested by calling `main([...])` under `contextlib.redirect_stdout`/`redirect_stderr`, and every test is named `tests.test_<module>.<Module>Tests.test_<name>` (C-02).
- Every `main` prints exactly `usage: python3 -m spike.<module> <argument>` on stderr and returns 2 when its argument is missing (for `spike.heartbeat`, missing or not a non-negative integer), 1 with the `OSError` message when a file cannot be read, 0 otherwise (C-02).

## One-way doors

- `docs/SPEC.md` — frozen at birth; scope moves only through `docs/SCOPE.md` and a decision record.
- The probe issue's number, 1 — the probe task's third action and `cloud_check.py --probe-issue 1` are written against it.

## House rules

- Each `spike` module ends with `if __name__ == "__main__": raise SystemExit(main())`; a test class is `<Module>Tests`.
- `spike/__init__.py` carries `# C-02`; `tools/check_stdlib_only.py` carries `# C-01`; a definition that implements a contract's Shape says so with a `# C-NN` comment (harness D-044).
- Verify steps name test ids the suite prints: `tests.test_<module>.<Module>Tests.test_<name>`.
- The suite and the checks run through `tools/py` — the first Python 3.11+ on PATH — never bare `python3`; output from an older interpreter is not evidence for any verify step (C-01, D-004).

---

**Growth log.** This file grows when an agent decision is overturned — an
overturn means an intent that was never written down, which now becomes an
invariant so it can never be missed again. Append the date, the invariant, and
the brief it came from.

| Date | Invariant added | From |
|---|---|---|
