# AD-2-1 — test_greet unbinds `spike.greet` from the package namespace

- **Date:** 2026-11-30
- **Decided by:** agent (work session on #2)
- **Status:** `AGENT-DECIDED / PROVISIONAL` — ratified when the PR merges
- **Contracts touched:** none
- **Category:** test-isolation
- **Feature:** #2

> Written **before** the code that embodies it.

## Question

Importing `spike.greet` makes Python bind `greet` as an attribute of the
`spike` package, so `tests.test_package.PackageTests.test_spike_package_defines_nothing_public`
(which asserts `dir(spike)` has no public name) fails whenever the suite runs it
in the same process as `tests/test_greet.py` — as `unittest discover` does. The
issue requires that test to keep passing and forbids touching any file but
`spike/greet.py` and `tests/test_greet.py`: how does `tests/test_greet.py`
coexist with it?

Observed, with the bodies in place and `test_package.py` unchanged:

```
test_spike_package_defines_nothing_public (tests.test_package.PackageTests.test_spike_package_defines_nothing_public) ... FAIL
AssertionError: Lists differ: ['greet'] != []
```

## Options considered

| Option | For | Against |
|---|---|---|
| A. `tests/test_greet.py` deletes the `greet` attribute from `spike` right after importing it, keeping its own reference to the module | Inside the two files the issue allows; order-independent (runs at import, before any test); `test_package` keeps checking what it was written to check — that `spike/__init__.py` gained no code | A test module tidying another module's namespace is unusual; the next capability's test needs the same line |
| B. Change `tests/test_package.py` to ignore submodules | The root cause is there | Requirement 5 forbids touching it; it is planning's |
| C. Escalate | Nothing decided by the agent | The written requirement (verify step: "still passes (`spike/__init__.py` gained no code)") already says what the test is for; A meets it without deciding anything new |

## Choice

A. The verify step names the intent of `test_package` — that `spike/__init__.py`
gained no code — and the attribute it trips on comes from the import system,
not from `spike/__init__.py`. Removing that binding in the test module restores
exactly the namespace `spike/__init__.py` defines, so `test_package` keeps
judging what it was written to judge. The underlying fragility of
`test_package` is filed as a backlog issue for planning, since #3 meets it too.

## Classification — the three tests

**1. Reversible?** ✓

The seam is the `del spike.greet` line in `tests/test_greet.py`, marked
`# AD-2-1`: reversing it is deleting that line once `test_package` ignores
submodules. One file, no stored data.

**Could the module compute this value from information it already has?** Not a
value — a test-isolation step; no knob is introduced.

**2. Local?** ✓

Touches no contract's Shape: C-02's layout, names, signatures and test ids are
unchanged, and `spike/` is untouched by it. It lives in a test file this issue
creates.

**3. Intent-independent?** ✓

Answerable from the issue alone: requirement 5 (only `spike/greet.py` and
`tests/test_greet.py`) and the `test_package` verify step, which states the
test's intent.

**Verdict:** all three pass — decided autonomously and filed here.

## What would change this

- `tests/test_package.py` is amended in planning to ignore submodules — then
  the line goes.
- Planning decides a capability module should be visible as `spike.<module>`
  after import — then `test_package` itself changes.
