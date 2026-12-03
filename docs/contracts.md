# Contract registry — autocoder-cloud-spike

> Every shared design surface in this project, with an ID. A surface is a
> contract if more than one feature can be wrong about it: a table schema, a
> module interface, a payload shape, a cross-cutting policy.
>
> Maintained **only** in planning conversations. Two derived quantities do real
> work: **fan-out** drives scheduling (high-coupling features run first, so
> structural questions surface while the exposed queue is short), and
> **exposure** drives blocking (when a contract is in question, exactly the
> features touching it are soft-blocked). Since harness D-039 each contract also
> carries a fenced block the harness reads: `paths:` (the globs it owns — a
> loop session writing under them without declaring the contract is warned
> at the edit and blocked at Stop until a brief names it) and `tests:` (the
> commands that pin its Shape, run at Stop for every session that declares
> or touches it).
>
> Last amended: 2026-12-02 by D-006

## Status vocabulary

| Status | Meaning |
|---|---|
| `settled` | Fully specified. Features may build against it without asking |
| `draft` | Specified enough to build one feature, expected to firm up |
| `in-question` | An open escalation concerns it. Features touching it are soft-blocked with `blocked-by:E-<issue>-<n>` |
| `expanding` | Its Shape is changing without breaking anyone: the new `version:` and the one it `supersedes:` are both valid while every consumer migrates (harness D-058) |
| `contracting` | Every consumer has migrated; the old shape goes once the `remove-after:` issue closes. A PR changing what it owns waits for a human |
| `deprecated` | Replaced by its `successor:`. The stamp refuses a feature touching it without also naming the successor — a migration or removal declares both, `touches: [C-old, C-new]` — and a PR changing what it owns waits for a human |

A feature may declare the version it builds against, `touches: [C-03@2]`;
bare, it builds against the current `version:`. An escalation that doubts one
version, `C-03@1`, blocks only that version's builders. An amendment that
changes a **settled** contract's Shape with consumers already built goes
expand → migrate → contract, one feature per consumer, unless its record says
`Accepts breaking change: <why>`.

## Registry

| ID | Surface | Owner section | Status | Open questions |
|---|---|---|---|---|
| C-01 | Harness configuration: `.autocoder/config.yml`, the CI workflow, the allow rules, the F-06 checker, the `tools/py` interpreter chooser | PLAN §2.3 | settled | — |
| C-02 | `spike` package layout and test convention: one module and one `TestCase` module per capability, stdlib only | PLAN §2.1 | settled | — (SPEC Q1 answered: the cloud VM runs Python 3.11.18, and every host runs the suite through `tools/py` — D-004) |

## Specifications

One subsection per contract. This is the text a work session reads when its issue
declares `touches: [C-0N]`, so it must be complete enough to build against
without opening anything else. The fenced `yaml` block at the end of each is
what `hooks/_contracts.py` reads (harness D-039): its key is the contract's id;
`paths` are globs against the project root, taken from the owner section's
`Paths:` line in PLAN §2; `tests` are the commands that pin the Shape; `status`
mirrors the registry table.

### C-01 — Harness configuration

- **Owner section:** PLAN §2.3
- **Status:** settled
- **Shape:**
  ```
  .autocoder/config.yml — the harness's template (harness C-01) with these values set:
    always_on.enabled: true          (the one key the spike exists to exercise; harness D-104)
    project.rigor: full
    merge.policy: auto               (moot while no supervisor runs; set so /run never asks)
    sessions.backend: cloud          (D-003 — the supervisor fires the cloud tasks; #350 fired them by hand before)
    cloud.triggers: {author: <work task id>, fixer: <the same work task id>, probe: <probe task id>, test_author: ""}
                                     (trigger IDS, never tokens — the operator filled author and probe in #350 step 3;
                                     fixer is the work task because its prompt branches on the payload's mode= (D-003);
                                     the keychain holds one token per account: author, fixer, probe)
    concurrency: {max_sessions: 3, max_per_contract: 1, uncounted_contracts: ["C-02"]}
                                     (D-003; harness D-112 — every feature declares C-02, so it is not counted)
    budget.max_sessions_per_run: 40  (D-005 — a ladder rung is 8 work + 8 reviews before any retry, review fix or re-review;
                                     24 was D-003's sizing for six features)
    cloud.launcher_triggers: [<launcher task trigger id>]
                                     (D-005, harness D-122 — while the list is set every cloud fire goes to the launcher task,
                                     whose nested `claude -p` runs the stamped tier's model and posts the cost marker;
                                     cloud.triggers.* stay set and unfired; keychain account `launcher` holds its token)
    concurrency.max_cloud_sessions: 8
                                     (D-005, harness D-122 — cloud sessions count against this; max_sessions bounds the local
                                     reviews alone. Round 7b laddered it 4 → 6 → 8 by the operator's commits on main (harness
                                     #585); every rung was clean, and D-006 wrote 8 back as the cap)
    budget.usage_share: 0.5          (D-005 — dispatch only while each usage window's reading plus the seeds is under half)
    timeouts.session_ms: 7200000     (D-005 — the ceiling on one work session: round 7a's 48-minute verify plus its session)
    cloud.progress_deadline_ms: 5400000
                                     (D-005 — a claimed cloud session silent on GitHub this long is abandoned; round 7a's verify
                                     is silent for 48 minutes, so 90, kept below session_ms)
    commands.test:         tools/py -m unittest discover -s tests -t .
    commands.test_verbose: tools/py -m unittest discover -s tests -t . -v
    commands.format:       tools/py -m compileall -q tests tools spike
    commands.presubmit:    tools/py -m compileall -q tests tools spike && tools/py tools/check_stdlib_only.py && tools/py tests/test_control_docs.py && tools/py -m unittest discover -s tests -t . -v
    every other commands.* slot, data.*, hooks.before_run: empty
                                     (every Python the commands run goes through tools/py, never bare python3 — D-004)
  .github/workflows/autocoder.yml — the harness's templates/ci.yml, unedited; reads the config on every PR
  .claude/settings.json — init.sh's narrow gh/git rules plus one rule per presubmit segment:
    Bash(tools/py -m compileall:*), Bash(tools/py tools/check_stdlib_only.py:*),
    Bash(tools/py tests/test_control_docs.py:*), Bash(tools/py -m unittest:*),
    and the same four with python3, for a session running a command by hand on the cloud VM
  tools/py — #!/bin/sh; execs the first of python3, python3.11, python3.12, python3.13, python3.14 on PATH
    whose sys.version_info >= (3, 11), passing its arguments through; exit 1 with one line on stderr
    naming PLAN §5's floor when none qualifies (D-004)
  tools/check_stdlib_only.py — exit 1 naming any import in spike/ or tests/ outside
    sys.stdlib_module_names ∪ {spike, tests}, except one inside a try whose handler
    names ImportError or ModuleNotFoundError (optional — D-001); exit 0 with one WARN
    line on a Python without sys.stdlib_module_names (< 3.10), since it cannot judge
  ```
- **Rules:** every command that runs Python runs it through `tools/py`, never bare `python3` — the floor is Python 3.11 (PLAN §5), and a suite run below it is not evidence for any verify step (D-004); no file under these paths holds a token, secret or credential — `cloud.triggers` holds ids only; `always_on.enabled` is `true` from the birth commit until the repository is deleted and no session changes it; the workflow is never edited for a command change — the config is; a feature whose `touches:` names C-01 needs a `[test]` smoke step (harness D-055), and no feature of this project does; the test command is written in three places by design — `commands.test` and `commands.presubmit` here, C-02's `tests:` block, and PLAN §5 — and a change to it edits all three in one planning pass, never one alone; every feature of this project declares C-02, so C-02 is uncounted for the per-contract cap and a contract only some features declare is counted (D-003); `sessions.backend` is `cloud` from D-003 on and is changed only by planning; `concurrency.max_cloud_sessions` was the one key the operator changed between round 7b's runs — a commit on `main` citing harness #585, never while a supervisor ran (D-005); the ladder ended clean at 8 and D-006 wrote it back, so since D-006 the key is planning's like the rest of C-01.
- **In code:** `tools/check_stdlib_only.py` and `tools/py` carry `# C-01`
- **Amended by:** birth; D-001 (checker accepts guarded optional imports; `tests:` pins it); D-003 (backend cloud, fixer trigger, concurrency, budget; `tests:` pins the backend); D-004 (the commands run through `tools/py`, the first Python 3.11+ on PATH; `tests:` pins the floor); D-005 (the launcher route's three keys the operator set at 373f8b2, the long job's two timeouts, the ladder's budget; `tests:` pin the launcher trigger and the timeouts); D-006 (the ladder's cap written back as 8; `tests:` pin it)

```yaml
C-01:
  paths: [".autocoder/**", ".github/**", ".claude/**", "tools/**"]
  tests:
    - awk '/^always_on:/{getline; found=($0 ~ /enabled: true/)} END{exit !found}' .autocoder/config.yml
    - awk '/^sessions:/{getline; found=($0 ~ /backend: cloud/)} END{exit !found}' .autocoder/config.yml
    - tools/py -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 11) else 1)'
    - awk '/^  launcher_triggers: \["trig_/{found=1} END{exit !found}' .autocoder/config.yml
    - awk '/^  session_ms:/{s=$2} /^  progress_deadline_ms:/{p=$2} END{exit !(s+0 >= 7200000 && p+0 >= 5400000 && p+0 < s+0)}' .autocoder/config.yml
    - awk '/^  max_cloud_sessions:/{found=($2+0 == 8)} END{exit !found}' .autocoder/config.yml
    - tools/py tests/test_control_docs.py
    - tools/py tools/check_stdlib_only.py
  status: settled
```

### C-02 — `spike` package layout and test convention

- **Owner section:** PLAN §2.1
- **Status:** settled
- **Shape:**
  ```
  spike/__init__.py            no code — a comment at most; created at birth; never gains a statement.
                               Pinned by tests/test_package.py, which parses the file; a submodule the
                               import system binds on the package (spike.greet after `import spike.greet`)
                               is not code here (D-002)
  spike/<module>.py            one per capability — greet.py (CAP-1), wordcount.py (CAP-2), reverse.py (CAP-3),
                               shout.py (CAP-4), linecount.py (CAP-5), charcount.py (CAP-6) (D-003);
                               heartbeat.py (CAP-7), the twenty-four of CAP-8–CAP-31 (D-005) and the two of CAP-32–CAP-33 (D-006) — whisper, titlecase, swapcase, vowels, palindrome, initials, rot13, sortwords, snake, kebab, digits, dedupe, longest, alternate, wrap, squeeze, uniquechars, lastword, capitalize
                               take <text>; bytecount, blanklines, firstline, lastline, longestline, sha256, trimlines take <file> (D-005; PLAN §2.1's table signs each)
    <fn>(…) -> …               the pure function, as PLAN §2.1 signs it — spike.heartbeat.heartbeat(seconds, sleep=time.sleep)
                               is pure given its `sleep`, and sleeps for real by default (D-005)
    main(argv: list[str] | None = None) -> int
                               argv None → sys.argv[1:]; prints the result; 0 on success,
                               2 with one usage line on stderr when the argument is missing (for heartbeat: missing,
                               or not a non-negative integer — D-005),
                               1 with the OSError message on stderr when a file cannot be read
    usage line                 exactly `usage: python3 -m spike.<module> <argument>` on stderr — `<name>` for greet,
                               `<text>` for reverse, shout and D-005's text capabilities, `<file>` for wordcount, linecount,
                               charcount and D-005's file capabilities, `<seconds>` for heartbeat
    main's output              the function's return printed with a newline — a str as is, an int as digits, a bool as
                               `yes`/`no` (palindrome), a list one element per line (heartbeat) (D-005)
    if __name__ == "__main__": raise SystemExit(main())
  tests/__init__.py            empty; created at birth
  tests/test_package.py        the package test — PackageTests.test_spike_package_defines_nothing_public:
                               ast.parse(spike/__init__.py).body == []; imports the package `spike` alone;
                               amended only in planning (D-002)
  tests/test_<module>.py       one per capability; `class <Module>Tests(unittest.TestCase)`;
                               methods test_*; CLI tested by calling main([...]) under
                               contextlib.redirect_stdout / redirect_stderr, never a subprocess
    long slice                 a test method decorated @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", …) is a
                               wall-clock slice, run only by its issue's verify steps; only tests/test_heartbeat.py has
                               them — test_long_slice_01 … test_long_slice_12, heartbeat(240) each, 48 minutes together (D-005)
  test id                      tests.test_<module>.<Module>Tests.test_<name> — what
                               `python3 -m unittest <id>` runs and what `-v` prints on 3.11+
  imports                      standard library, and spike.<own module> from its test; nothing else —
                               except an import inside try … except ImportError / ModuleNotFoundError,
                               which is optional and allowed because the file runs without it (D-001)
  ```
- **Rules:** a capability's module imports no sibling module of `spike` and never `tests`; a capability's test module imports exactly one `spike` module — its own — and `tests/test_package.py` imports the package alone; no test reads or edits the `spike` package's namespace (`dir(spike)`, `del spike.<module>`) — what `spike/__init__.py` defines is read from the file (D-002); no module reaches the network, the clock or the filesystem except a file-reading `main` — `spike.wordcount.main`, `spike.linecount.main`, `spike.charcount.main` and D-005's `<file>` capabilities' `main`s (`bytecount`, `blanklines`, `firstline`, `lastline`, `longestline`, `sha256`, `trimlines`) — reading the file it is given, and its test writing a `tempfile` (D-003, D-004), and `spike.heartbeat`, whose `heartbeat` calls its `sleep` argument — `time.sleep` by default — and whose twelve `SPIKE_LONG`-gated slices run that default while every other test of it injects a recorder; no test file anywhere writes the token `sleep(` (D-005); no manifest (`requirements*.txt`, `pyproject.toml`, `setup.cfg`) is ever added — a dependency is out of scope, not a decision; an import outside the standard library is allowed only inside a `try` whose handler names `ImportError` or `ModuleNotFoundError`, and the file must behave correctly when it is absent (D-001).
- **In code:** `spike/__init__.py` carries `# C-02`
- **Amended by:** birth; D-001 (optional-import exemption); D-002 (test_package reads the file, not the namespace); D-003 (four more modules — additive; the existing `tests:` run the suite, so no `tests:` change); D-004 (Rules name the three file-reading `main`s; `tests:` run through `tools/py`; SPEC Q1 closed); D-005 (twenty-five more modules — additive, D-003's precedent; heartbeat's injectable sleep and the `SPIKE_LONG` slices; `tests:` pin that no test file sleeps); D-006 (two more modules — additive, D-003's precedent, no `tests:` change; Rules name the ten file-reading `main`s, planning notes #72/#73)

```yaml
C-02:
  paths: ["spike/**", "tests/**"]
  tests:
    - tools/py -m unittest discover -s tests -t . -v
    - tools/py tools/check_stdlib_only.py
    - sh -c 'grep -rqE "(^|[^[:alnum:]_])sleep\(" tests; test $? -eq 1'
  status: settled
```

## Fan-out is computed, never written

How many **open** features declare each contract is read from the issues at
the moment it is needed — by the supervisor for scheduling, by a work
session's brief, by the reviewer's locality audit, by planning (harness D-040):

```bash
gh issue list --label autocoder --state open --limit 200 --json number,body | python3 "$PLUGIN_ROOT/hooks/_contracts.py" --fan-out
```

One line per registered contract, `C-NN <count>`, zero included. A contract
with fan-out 0 is local by definition — a decision touching only such
contracts passes the locality test. No table here: it would be stale the
moment an issue closed.
