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
> Last amended: 2026-11-30 by D-003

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
| C-01 | Harness configuration: `.autocoder/config.yml`, the CI workflow, the allow rules, the F-06 checker | PLAN §2.3 | settled | — |
| C-02 | `spike` package layout and test convention: one module and one `TestCase` module per capability, stdlib only | PLAN §2.1 | settled | SPEC Q1 — the printed form of a unittest id depends on the cloud VM's Python version |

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
    budget.max_sessions_per_run: 24  (D-003)
    commands.test:         python3 -m unittest discover -s tests -t .
    commands.test_verbose: python3 -m unittest discover -s tests -t . -v
    commands.format:       python3 -m compileall -q tests tools spike
    commands.presubmit:    python3 -m compileall -q tests tools spike && python3 tools/check_stdlib_only.py && python3 tests/test_control_docs.py && python3 -m unittest discover -s tests -t . -v
    every other commands.* slot, data.*, hooks.before_run: empty
  .github/workflows/autocoder.yml — the harness's templates/ci.yml, unedited; reads the config on every PR
  .claude/settings.json — init.sh's narrow gh/git rules plus one rule per presubmit segment:
    Bash(python3 -m compileall:*), Bash(python3 tools/check_stdlib_only.py:*),
    Bash(python3 tests/test_control_docs.py:*), Bash(python3 -m unittest:*)
  tools/check_stdlib_only.py — exit 1 naming any import in spike/ or tests/ outside
    sys.stdlib_module_names ∪ {spike, tests}, except one inside a try whose handler
    names ImportError or ModuleNotFoundError (optional — D-001); exit 0 with one WARN
    line on a Python without sys.stdlib_module_names (< 3.10), since it cannot judge
  ```
- **Rules:** no file under these paths holds a token, secret or credential — `cloud.triggers` holds ids only; `always_on.enabled` is `true` from the birth commit until the repository is deleted and no session changes it; the workflow is never edited for a command change — the config is; a feature whose `touches:` names C-01 needs a `[test]` smoke step (harness D-055), and no feature of this project does; the test command is written in three places by design — `commands.test` and `commands.presubmit` here, C-02's `tests:` block, and PLAN §5 — and a change to it edits all three in one planning pass, never one alone; every feature of this project declares C-02, so C-02 is uncounted for the per-contract cap and a contract only some features declare is counted (D-003); `sessions.backend` is `cloud` from D-003 on and is changed only by planning.
- **In code:** `tools/check_stdlib_only.py` carries `# C-01`
- **Amended by:** birth; D-001 (checker accepts guarded optional imports; `tests:` pins it); D-003 (backend cloud, fixer trigger, concurrency, budget; `tests:` pins the backend)

```yaml
C-01:
  paths: [".autocoder/**", ".github/**", ".claude/**", "tools/**"]
  tests:
    - awk '/^always_on:/{getline; found=($0 ~ /enabled: true/)} END{exit !found}' .autocoder/config.yml
    - awk '/^sessions:/{getline; found=($0 ~ /backend: cloud/)} END{exit !found}' .autocoder/config.yml
    - python3 tests/test_control_docs.py
    - python3 tools/check_stdlib_only.py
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
                               shout.py (CAP-4), linecount.py (CAP-5), charcount.py (CAP-6) (D-003)
    <fn>(…) -> …               the pure function, as PLAN §2.1 signs it
    main(argv: list[str] | None = None) -> int
                               argv None → sys.argv[1:]; prints the result; 0 on success,
                               2 with one usage line on stderr when the argument is missing,
                               1 with the OSError message on stderr when a file cannot be read
    usage line                 exactly `usage: python3 -m spike.<module> <argument>` on stderr — `<name>` for greet,
                               `<text>` for reverse and shout, `<file>` for wordcount, linecount and charcount
    if __name__ == "__main__": raise SystemExit(main())
  tests/__init__.py            empty; created at birth
  tests/test_package.py        the package test — PackageTests.test_spike_package_defines_nothing_public:
                               ast.parse(spike/__init__.py).body == []; imports the package `spike` alone;
                               amended only in planning (D-002)
  tests/test_<module>.py       one per capability; `class <Module>Tests(unittest.TestCase)`;
                               methods test_*; CLI tested by calling main([...]) under
                               contextlib.redirect_stdout / redirect_stderr, never a subprocess
  test id                      tests.test_<module>.<Module>Tests.test_<name> — what
                               `python3 -m unittest <id>` runs and what `-v` prints on 3.11+
  imports                      standard library, and spike.<own module> from its test; nothing else —
                               except an import inside try … except ImportError / ModuleNotFoundError,
                               which is optional and allowed because the file runs without it (D-001)
  ```
- **Rules:** a capability's module imports no sibling module of `spike` and never `tests`; a capability's test module imports exactly one `spike` module — its own — and `tests/test_package.py` imports the package alone; no test reads or edits the `spike` package's namespace (`dir(spike)`, `del spike.<module>`) — what `spike/__init__.py` defines is read from the file (D-002); no module reaches the network, the clock or the filesystem except `spike.wordcount.main` reading the file it is given and its test writing a `tempfile`; no manifest (`requirements*.txt`, `pyproject.toml`, `setup.cfg`) is ever added — a dependency is out of scope, not a decision; an import outside the standard library is allowed only inside a `try` whose handler names `ImportError` or `ModuleNotFoundError`, and the file must behave correctly when it is absent (D-001).
- **In code:** `spike/__init__.py` carries `# C-02`
- **Amended by:** birth; D-001 (optional-import exemption); D-002 (test_package reads the file, not the namespace); D-003 (four more modules — additive; the existing `tests:` run the suite, so no `tests:` change)

```yaml
C-02:
  paths: ["spike/**", "tests/**"]
  tests:
    - python3 -m unittest discover -s tests -t . -v
    - python3 tools/check_stdlib_only.py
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
