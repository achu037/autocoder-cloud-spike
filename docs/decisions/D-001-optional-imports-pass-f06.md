# D-001 — An import guarded by `except ImportError` is optional, and F-06 lets it pass

- **Date:** 2026-11-30
- **Decided by:** human (planning conversation)
- **Status:** accepted
- **Triggered by:** escalation E-2-1
- **Contracts amended:** C-01, C-02
- **Deprecates:** none
- **Accepts breaking change:** no — C-01's Shape gains a case the checker accepts; nothing built against it breaks, and no consumer is a feature
- **Issues affected:** #2, #3
- **Hypothesis:** #2's next attempt reaches a green presubmit on `main` + `feature/2-greet` without touching `tools/` or `tests/test_control_docs.py`, and opens its PR; #3 never raises this escalation
- **How we will know:** #2 has a PR whose Stop gate shows `[F-06] ... 0 offending import(s)`; `escalations_per_contract` for C-01 and C-02 stays at this one
- **Review by:** 2026-12-31

## Question

Does F-06's rule — nothing under `spike/` or `tests/` imports a package outside the standard library — forbid an import inside a `try` whose handler catches `ImportError`, when the file runs correctly without it?

## Context

`tests/test_control_docs.py` is the harness's F-00, copied at birth; it imports `pytest` inside `try/except ImportError` so that it skips under pytest and silently falls back to plain `python3` when pytest is absent. `tools/check_stdlib_only.py` flagged it, so the presubmit's second segment was red on `main` from the birth commit, and the first cloud work session (#2, attempt 6) could not open a PR (harness D-080). Birth never saw it: this Mac's `python3` is 3.9.6, which lacks `sys.stdlib_module_names`, so the checker printed its WARN and exited 0; the cloud VM's Python 3.10+ was the first that could judge.

## Options considered

| Option | For | Against |
|---|---|---|
| A. The checker skips an import inside a `try` whose handler names `ImportError` or `ModuleNotFoundError` | Keeps F-00 as the harness ships it; an optional import that degrades gracefully meets F-06's purpose — the file runs in a VM that installs nothing | The checker is less literal; the exemption is reasoned, so it must be written into C-02 |
| B. Remove the `pytest` branch from this project's F-00 | Checker stays literal | Diverges from the harness template; every update of F-00 reintroduces the red |
| C. Allow-list `tests/test_control_docs.py` | Smallest diff | A whole-file exemption hides any later real violation in that file |

## Decision

> `tools/check_stdlib_only.py` ignores every `import` and `from … import` inside the body of a `try` whose `except` names `ImportError` or `ModuleNotFoundError` (alone or in a tuple). A bare `except` or `except Exception` does not qualify. C-02's import rule reads "standard library, and `spike.<own module>` from its test; an import outside them only inside `try … except ImportError`, so the file runs without it". The synopsis invariant says the same in one clause.

## Rationale

F-06 protects portability — the code must run in a bare cloud VM — not the literal absence of a non-stdlib name in the source. A guarded optional import is exactly a portable one. Option B trades a one-line reading of the invariant for a permanent divergence from a file the harness owns; Option C exempts a file rather than a pattern. The exemption is narrow by construction: the handler must name the import error, so a `try/except Exception` around `import numpy` is still a finding (verified on Python 3.11).

## Consequences

- **Contract changes:** C-01's Shape for the checker gains the guarded-import case and its `tests:` gains `python3 tools/check_stdlib_only.py`, so the new Shape is pinned (harness D-039: on a tree holding the guarded import, a return to the literal reading turns it red). C-02's `imports` line and Rules state the exemption.
- **Plan changes:** §2.2 `May not:` and §4 "Standard library only" gain the same clause.
- **Synopsis changes:** the "Standard library only" invariant gains "an import guarded by `except ImportError` is optional and allowed".
- **Blocks lifted:** `needs-human` removed from #2; no `blocked-by:E-2-1` label existed (no supervisor ran)
- **New work:** none. Backlog #4 (`tests/test_package.py` vs in-process imports) stays parked.
- **New check:** none, because F-06 is the check and it caught this on the first Python that could judge. The gap was procedural — birth's presubmit ran on a Python 3.9 that cannot judge — and this record notes it: run `python3.11 tools/check_stdlib_only.py` before committing control documents on this machine.

## What would change this

A guarded import that passes F-06 and then fails in the cloud VM anyway — a file whose fallback path is not actually stdlib-complete. That would send the rule back toward Option B or a per-file list.

## Supersedes

Nothing.
