# D-002 — `tests/test_package.py` reads `spike/__init__.py`, not the package namespace

- **Date:** 2026-11-30
- **Decided by:** human (planning conversation)
- **Status:** accepted
- **Triggered by:** escalation E-2-2
- **Contracts amended:** C-02
- **Deprecates:** none
- **Accepts breaking change:** no — C-02's Shape is clarified, not changed: `spike/__init__.py` still never gains code; only the way the suite checks it moves, from the runtime namespace to the file. No consumer breaks, and the test id every issue names is unchanged
- **Issues affected:** #2, #3, #4
- **Hypothesis:** #2's next attempt opens its PR with `tests/test_greet.py` importing `spike.greet` alone, no AD-2-1 and no decision brief for the plan-reviewer to reject; #3 passes `tests.test_package.PackageTests.test_spike_package_defines_nothing_public` with no namespace-tidying line
- **How we will know:** #2's PR diff holds no `import spike` / `del spike.greet`; `escalations_per_contract` for C-02 stays at two (E-2-1, E-2-2); #3 raises no escalation about `test_package`
- **Review by:** 2026-12-31

## Question

When importing `spike.<module>` binds `<module>` on the `spike` package, does a capability's test tidy that binding away so `test_package`'s `dir(spike)` assertion holds — or does `test_package` stop reading the namespace?

## Context

Birth wrote `tests/test_package.py` to pin C-02's rule that `spike/__init__.py` never gains code, as `dir(spike)` having no public name. That reads the runtime namespace, and Python's import system binds every imported submodule there: `['greet'] != []` as soon as `tests/test_greet.py` exists in the same `unittest discover` process. Attempt 6 of #2 could not touch `test_package.py` (requirement 5) and worked around it with `import spike; del spike.greet` (AD-2-1), filing the root cause as backlog #4. Attempt 7's plan-reviewer rejected the brief on the Local test: the line is a convention #3 would have to copy, so it changes C-02's test Shape while C-02 has fan-out 2, and `import spike` is outside C-02's "spike.<own module> from its test; nothing else".

## Options considered

| Option | For | Against |
|---|---|---|
| A. `tests/test_package.py` parses `spike/__init__.py` and asserts it holds no statement; capability tests change nothing | Root fix; checks what the test says it checks; C-02's import rule and #2/#3's bodies untouched; the test id stays, so no issue is re-stamped | A planning pass, and a file #2 may not touch — planning touches it |
| B. Ratify AD-2-1 in C-02: each capability test may `import spike` and `del spike.<module>` | #2's branch ships as it is | Every capability test carries a line about another module's namespace; C-02's import rule loosens; the test still reads a namespace it does not own |
| C. Drop the `test_package` verify step from #2 and #3 | Nothing to write | A red suite blocks every PR |

## Decision

> `tests/test_package.py` reads the file: `ast.parse(spike/__init__.py).body == []`, under the existing id `tests.test_package.PackageTests.test_spike_package_defines_nothing_public`. A submodule the import system binds on the package is not code in `spike/__init__.py` and is not the test's subject. No test reads or edits the `spike` package's namespace — not `dir(spike)`, not `del spike.<module>`. A capability's test imports exactly one `spike` module, its own; `tests/test_package.py` imports the package alone, and is amended only in planning.

## Rationale

The test's stated intent — and the verify step every issue carries — is "`spike/__init__.py` gained no code". The namespace is the wrong instrument for that: it mixes the file's definitions with the import system's bindings, so the assertion was true only while the package was empty of submodules, which is exactly the state every feature ends. Reading the file is the direct measure, catches `import os` in `__init__.py` (a `ModuleType` filter would not), and is independent of test order and of which modules share the process. Option B pushed the fragility into every consumer instead of removing it, which is why the reviewer saw it as a convention and not a local choice. Verified on Python 3.11 in a worktree of `feature/2-greet` with the AD-2-1 lines removed: 4 tests OK, the presubmit's four commands green, and `import os; VERSION = 1` in `__init__.py` fails it with `['Import', 'Assign'] != []`.

## Consequences

- **Contract changes:** C-02's Shape names `tests/test_package.py` and says how `spike/__init__.py`'s "never gains code" is pinned (by parsing the file); its Rules say no test reads or edits the `spike` package namespace, and distinguish a capability's test (imports its own module) from the package test (imports the package). C-02's existing `tests:` already runs the suite, so the clarified Shape is pinned without a `tests:` change (harness D-039).
- **Plan changes:** §2.2 Public surface names `tests/test_package.py`.
- **Synopsis changes:** none — the rule is C-02's and narrow; the existing test invariant already says how tests are written.
- **Blocks lifted:** `needs-human` removed from #2; no `blocked-by:E-2-2` label existed (no supervisor ran). `in-progress` and the assignee stay — the cloud session needs both.
- **New work:** none. Backlog #4 is closed by this commit — its fix is `tests/test_package.py` here. #2's next attempt removes AD-2-1, `import spike` and the `del` line; #3 needs nothing.
- **New check:** none, because the suite itself caught this on the first capability — the check was present, the test was wrong. What birth should have asked of a test that pins a *file* property is that it read the file, not a runtime object; this record is that lesson.

## What would change this

A planning decision that a capability module should be reachable as `spike.<module>` without an explicit import — then `spike/__init__.py` gains code by design, this test goes, and C-02's "never gains code" goes with it.

## Supersedes

Nothing. D-001's `New work:` note that #4 "stays parked as backlog" is overtaken by this record, which closes #4; D-001 itself stands.
