# CLAUDE.md — autocoder-cloud-spike

A throwaway project for the autocoder-harness cloud spike
(achu037/autocoder-harness#350). It exists so a Claude Code **cloud** work
session — and, since D-003, the supervisor driving several at once — can run
the harness end to end on a repository that is not the harness; the code is
thirty-one trivial capabilities and is beside the point. Deleted when the spike is done.

## Build, test, run

Standard library only — nothing to install, nothing to activate. Python 3.11+:
`tools/py` picks the first such interpreter on PATH (D-004); never run the suite with a bare `python3`.

```bash
tools/py -m unittest discover -s tests -t . -v     # the suite; ids as tests.test_<module>.<Module>Tests.test_<name>
tools/py -m compileall -q tests tools spike        # the "format" slot: a syntax check (the stdlib has no formatter)
tools/py tools/check_stdlib_only.py                # F-06: no import outside the standard library
tools/py tests/test_control_docs.py                # F-00: the control documents agree with each other
python3 -m spike.greet <name>                      # CAP-1, once #2 lands
python3 -m spike.wordcount <file>                  # CAP-2, once #3 lands
python3 -m spike.reverse <text>                    # CAP-3, once #6 lands
python3 -m spike.shout <text>                      # CAP-4, once #7 lands
python3 -m spike.linecount <file>                  # CAP-5, once #8 lands
python3 -m spike.charcount <file>                  # CAP-6, once #9 lands
python3 -m spike.heartbeat <seconds>               # CAP-7 (D-005); CAP-8–CAP-31 are `python3 -m spike.<module> <text|file>`, PLAN §2.1's table
SPIKE_LONG=1 tools/py -m unittest tests.test_heartbeat -v   # the 48-minute long job — only CAP-7's verify steps run it
```

The presubmit is those first four, in that order, as `.autocoder/config.yml`
`commands.presubmit`; CI (`.github/workflows/autocoder.yml`) runs the same.

## Layout

- `spike/<module>.py` — one module per capability: a pure function and a `main(argv) -> int` (PLAN §2.1, contract C-02)
- `tests/test_<module>.py` — one `unittest.TestCase` class, `<Module>Tests`, per module; CLIs are tested by calling `main([...])`, never a subprocess
- `tools/check_stdlib_only.py` — the F-06 checker · `tools/py` — the interpreter chooser (Python 3.11+)
- `.autocoder/config.yml` — the harness's switches; `always_on.enabled: true` is why this repository exists (contract C-01)

## Control documents

- `docs/SPEC.md` — frozen birth record · `docs/SCOPE.md` — current scope (CAP-1–CAP-31)
- `docs/PLAN.md` — architecture, module boundaries, commands · `docs/contracts.md` — C-01, C-02
- `docs/SYNOPSIS.md` — the invariants every session is given · `docs/fitness.md` — F-04, F-06
- `docs/decisions/` — decision records D-001–D-005

## Harness rules that apply here

- Work on `feature/<N>-<slug>`; nothing reaches `main` except through a PR. Never edit `.autocoder/`, `.github/`, `.claude/` or `docs/` — those are planning's and the operator's.
- Issue #1 is the probe's report target: nothing but the probe task comments on it; nobody edits its body.
- Add no dependency and no manifest. If a feature seems to need one, it is out of scope — say so in the session comment and stop.
- A verify step's `[test]` id must be one the suite prints: `tests.test_<module>.<Module>Tests.test_<name>`.
