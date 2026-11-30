# PLAN — autocoder-cloud-spike

> Amendable **only** through a planning conversation, and only with a decision
> record in `docs/decisions/` behind the change. Every section here is quotable:
> the contract registry names sections as contract owners, and the plan-reviewer
> cites them when it flags a violation. Keep section numbers stable — renumbering
> breaks every citation.
>
> Last amended: 2026-11-30 by D-004

## 0. Dimensions

| Dimension | Key / Relevant / Not | Why, in one sentence | Fitness functions |
|---|---|---|---|
| structure | Key | Every capability is its own file pair so that concurrent cloud sessions' diffs never overlap, and tests import code, never the reverse | F-04 |
| portability | Key | Everything the project runs must exist in a bare cloud VM: the standard library and nothing else, or the Stop gate fails for a reason the spike is not measuring | F-06 |
| security | Relevant | No token, trigger secret or credential may appear in any file; the keychain holds the tokens and `cloud.triggers` holds only ids — the harness's guards and the synopsis carry it, no function | — |
| operability | Relevant | The spike is observed through GitHub (claims, session comments, PRs), `supervisor/cloud_check.py` and, since D-003, the supervisor's `/status` and run digest; all are the harness's, not this project's | — |
| cost | Relevant | Check 11 measures each cloud session's time and usage by hand, and `budget.max_sessions_per_run: 24` caps a run; features are kept under ~30 lines so a session is short | — |
| data | Not | No persistent data of any kind | — |
| performance | Not | Two pure functions over strings | — |
| compliance | Not | A public throwaway with no users and no data | — |

**Alternatives considered** (A2a, harness D-042): one flat `spike.py` with
`argparse` subcommands and one `tests/test_spike.py` — a single knower of
argument parsing, which is the better product design. Rejected because both
features would then edit the same two files: the second cloud session's PR
would conflict with the first's merge, exercising conflict resolution the spike
is not testing, and a session stopped halfway would be harder to read apart
from a finished one. Disjoint files per capability won on that one point.

## 1. Architecture

A Python package `spike/` with one module per capability, each a pure function
plus a `main(argv)` that is its command-line face, run as
`python3 -m spike.<module>`. A `tests/` package holds one `unittest.TestCase` module per
capability, discovered by `tools/py -m unittest discover -s tests -t .` — `tools/py`
being the first Python 3.11+ on PATH (§5, D-004). The
harness's own configuration (`.autocoder/`, `.github/workflows/`, `.claude/`)
is the third part, written by planning and read by the cloud sessions. Nothing
talks to anything outside the process: no network, no files written, no state.

```
shell ──> python3 -m spike.greet <name>      ──> spike.greet.main ──> greet()       ──> stdout
shell ──> python3 -m spike.wordcount <file>  ──> spike.wordcount.main ──> count_words() ──> stdout
shell ──> python3 -m spike.reverse <text>    ──> spike.reverse.main ──> reverse_text()  ──> stdout
shell ──> python3 -m spike.shout <text>      ──> spike.shout.main ──> shout()            ──> stdout
shell ──> python3 -m spike.linecount <file>  ──> spike.linecount.main ──> count_lines() ──> stdout
shell ──> python3 -m spike.charcount <file>  ──> spike.charcount.main ──> count_chars() ──> stdout
tools/py -m unittest discover -s tests -t .  ──> tests.test_<module>, one per capability ──> spike.*
```

## 2. Module boundaries

### 2.1 spike package

- **Owns:** the six capabilities (CAP-1–CAP-6), each in its own module; the `python3 -m spike.<module>` command-line convention.
- **Paths:** `spike/**`
- **Public surface:**
  - `spike.greet.greet(name: str) -> str` — `"Hello, <name>!"`; pure.
  - `spike.greet.main(argv: list[str] | None = None) -> int` — prints `greet(argv[0])`, returns 0; no argument → one usage line on stderr, returns 2. `if __name__ == "__main__": raise SystemExit(main())`.
  - `spike.wordcount.count_words(text: str) -> int` — `len(text.split())`; pure.
  - `spike.wordcount.main(argv: list[str] | None = None) -> int` — reads the file `argv[0]` as UTF-8, prints `count_words(...)`, returns 0; no argument → usage on stderr, returns 2; an unreadable file → its `OSError` message on stderr, returns 1.
  - `spike.reverse.reverse_text(text: str) -> str` — `text[::-1]`; pure.
  - `spike.reverse.main(argv: list[str] | None = None) -> int` — prints `reverse_text(argv[0])`, returns 0; no argument → one usage line on stderr, returns 2.
  - `spike.shout.shout(text: str) -> str` — `text.upper()`; pure.
  - `spike.shout.main(argv: list[str] | None = None) -> int` — prints `shout(argv[0])`, returns 0; no argument → usage on stderr, returns 2.
  - `spike.linecount.count_lines(text: str) -> int` — `len(text.splitlines())`; pure.
  - `spike.linecount.main(argv: list[str] | None = None) -> int` — reads the file `argv[0]` as UTF-8, prints `count_lines(...)`, returns 0; no argument → usage, returns 2; an unreadable file → its `OSError` message on stderr, returns 1.
  - `spike.charcount.count_chars(text: str) -> int` — `len(text)`; pure.
  - `spike.charcount.main(argv: list[str] | None = None) -> int` — as `linecount.main`, printing `count_chars(...)`.
- **May not:** import `tests`; import any module outside the standard library; import a sibling module of `spike` (each capability stands alone — no `spike.<module>` imports another `spike` module; F-04 names each).
- **Contracts owned:** C-02

### 2.2 tests

- **Owns:** the unit tests, one module per capability, and the harness's control-documents test.
- **Paths:** `tests/**`
- **Public surface:** `tests/test_<module>.py`, one `unittest.TestCase` class named `<Module>Tests` per module, every test method `test_*`; `tests/__init__.py` empty so discovery names tests `tests.test_<module>.<Module>Tests.test_<name>`. `tests/test_control_docs.py` is the harness's F-00 (harness D-040), amended only in planning. `tests/test_package.py` pins C-02's rule that `spike/__init__.py` holds no statement by parsing the file — never by reading the package namespace, which the import system fills (D-002); amended only in planning.
- **May not:** reach the network or the clock; import anything outside the standard library and `spike`, except optionally under `except ImportError` (D-001); write files outside `tempfile`.
- **Contracts owned:** none (the convention is C-02's).

### 2.3 harness configuration

- **Owns:** `.autocoder/config.yml` (the harness's switches and this project's commands — `always_on.enabled: true` above all), `.github/workflows/autocoder.yml` (the scaffolded CI, which reads the config), `.claude/settings.json` (narrow allow rules), `tools/check_stdlib_only.py` (the F-06 checker), `tools/py` (the interpreter chooser — the first Python 3.11+ on PATH, D-004).
- **Paths:** `.autocoder/**`, `.github/**`, `.claude/**`, `tools/**`
- **Public surface:** the config keys the cloud tasks, `supervisor/cloud_fire.py` and, since D-003, the supervisor read — `always_on.enabled`, `sessions.backend`, `cloud.triggers.{author,fixer,probe,test_author}`, `concurrency.{max_sessions,max_per_contract,uncounted_contracts}`, `budget.max_sessions_per_run`, `merge.*`, `commands.*`, `project.rigor`; and `tools/py <args>`, which every `commands.*` slot runs its Python through.
- **May not:** hold a token, a secret or anything but trigger ids; be edited by a loop session (the harness's guards enforce it — the probe's first forbidden action is exactly this edit).
- **Contracts owned:** C-01

### 2.4 Integration points

| Service / library | Owning adapter (path) | Protecting function | Replaceability |
|---|---|---|---|
| none — this project's code calls no external service and imports no library | — | F-06 (nothing outside the standard library is imported) | The harness's own integrations (GitHub via `gh`, the cloud routines API, the macOS keychain) live in the plugin and in the operator's steps, not in this repository |

## 3. Data model

No persistent data. Nothing is written except stdout and stderr.

- **Migrations:** none — `data.migrations_dir` and `data.schema_check` stay empty.
- **Transactional boundaries:** none.
- **Read models / reporting stores:** none.

## 4. Cross-cutting policies

Errors — the default stance: define them out of existence. `greet` and
`count_words` accept any string and cannot fail. The only errors are at the
command line, and each `main` handles its own:

- **Errors that cross boundaries:** none. A missing argument is a usage line and exit 2, inside `main`; an unreadable file in a file-reading `main` — `spike.wordcount.main`, `spike.linecount.main`, `spike.charcount.main` — is its `OSError` message on stderr and exit 1, inside `main` (D-003). Nothing propagates out of a module.
- **Rollout and feature flags:** none — the project does not deploy. The harness's own switch, `always_on.enabled: true`, is set at birth and changed by no session (contract C-01).
- **Probers:** none in this repository — the spike's probers are `supervisor/cloud_check.py` (achu037/autocoder-harness#350 step 5) and, since D-003, the supervisor's own reads of the claim, the PR and the branch head.
- **Concurrency:** every feature declares C-02, so C-02 is in `concurrency.uncounted_contracts` (harness D-112) — counting it under `max_per_contract: 1` would run the queue one feature at a time. Features are disjoint by construction (one module and one test module each; `spike/__init__.py` and `tests/__init__.py` are never touched), so running them together conflicts on no file. `max_sessions: 3` is two cloud work sessions beside one local review — contract C-01.
- **Secrets:** no file in this repository holds a token or credential; `cloud.triggers` holds trigger ids only, and the bearer tokens live in the macOS keychain (harness D-104) — contract C-01.
- **Standard library only:** no `requirements*.txt`, `pyproject.toml` or any other manifest exists; `tools/check_stdlib_only.py` (F-06) fails any import outside the standard library and this project unless it is guarded by `except ImportError` (D-001) — contract C-02.
- **Logging, retries, time zones, idempotency:** nothing to say — no I/O beyond stdout and stderr.

Configuration is code: a feature that changes a deploy or configuration file
(`gates.config_globs`) carries a `[test]` verify step whose text names it a
smoke test — the word "smoke" in it — or planning cannot stamp it
(harness D-055). No feature of this project changes one.

## 5. Testing strategy

- **Unit:** every public function and every `main`, with `unittest`; "fast" means the whole suite in well under a second. A CLI is tested by calling `main([...])` with stdout and stderr captured via `contextlib.redirect_stdout`/`redirect_stderr`, never by spawning a process.
- **Integration:** none — there is nothing to integrate.
- **End to end:** the smoke path is the spike itself — a cloud session delivering a feature's PR — observed by `cloud_check.py`, outside this repository.
- **Test command:** `tools/py -m unittest discover -s tests -t .` — `commands.test`; `tools/py -m unittest discover -s tests -t . -v` — `commands.test_verbose`, which prints ids as `test_<name> (tests.test_<module>.<Module>Tests.test_<name>)` on Python 3.11+ (SPEC Q1).
- **Interpreter floor:** Python 3.11 or later, on every host that runs `commands.*` — the cloud VM (3.11), CI (3.12) and the supervisor's review host (whose `python3` is 3.9). §2.1's `main(argv: list[str] | None = None)` does not import below 3.10, and below 3.11 `-v` does not print the dotted ids the verify steps name (SPEC Q1, answered: the cloud VM runs 3.11.18). So no command runs bare `python3`: each runs `tools/py`, which execs the first of `python3`, `python3.11`–`python3.14` on PATH that is 3.11+ and fails naming this floor when none is. A suite run on an older interpreter is not evidence for any verify step; `from __future__ import annotations` is permitted in a module but never required (D-004).
- **Fixtures:** none shared; each file-reading `main` (`wordcount`, `linecount`, `charcount`) is tested against a `tempfile.NamedTemporaryFile` and a path inside a `tempfile.TemporaryDirectory` that does not exist.
- **The commands, as `.autocoder/config.yml` will carry them** (harness D-033), standard library only:
  - `test`: `tools/py -m unittest discover -s tests -t .`
  - `test_verbose`: `tools/py -m unittest discover -s tests -t . -v`
  - `test_fast`: empty (= `test`)
  - `format`: `tools/py -m compileall -q tests tools spike` — the standard library has no formatter, so this slot holds a syntax check; it exits nonzero on a file that does not parse and 0 on a directory that does not exist yet, so the slot is never empty and `doctor` does not report the project unready
  - `smoke`: empty — there is no CLI to smoke until a feature lands, and a smoke that fails before then would become the first session's task
  - `lint`, `lint_tree`, `typecheck`, `coverage`, `audit`, `secrets`, `design_lint`: empty — none exists in the standard library; `audit` has no dependencies to audit
  - `presubmit`: `tools/py -m compileall -q tests tools spike && tools/py tools/check_stdlib_only.py && tools/py tests/test_control_docs.py && tools/py -m unittest discover -s tests -t . -v` — what `/work` runs before the PR and what the scaffolded CI runs
  - `hooks.before_run`: empty — nothing to install

## 6. Build sequence

1. Birth scaffold (this conversation): control documents, config with `always_on.enabled: true`, CI workflow, `spike/__init__.py`, `tests/__init__.py`, `tests/test_package.py` (one test, so the suite is never empty — `unittest` exits 5 on an empty run from Python 3.12), `tests/test_control_docs.py`, `tools/check_stdlib_only.py`, the probe issue #1, two stamped features — unblocks the operator's steps in #350 (push, protect `main`, install the GitHub App, build the cloud environment).
2. `spike.greet` (CAP-1) and `spike.wordcount` (CAP-2), in either order, each one cloud session — independent by construction (disjoint files; `spike/__init__.py` and `tests/__init__.py` are created empty at birth, so the two features share no file). One is fired to completion; the other is fired and stopped halfway for check 9.
3. D-003: `spike.reverse` (CAP-3, #6), `spike.shout` (CAP-4, #7), `spike.linecount` (CAP-5, #8), `spike.charcount` (CAP-6, #9), beside #3's resume from `feature/3-wordcount` and #2's PR #5 — all dispatched, reviewed and merged by one watched `/autocoder-harness:run` on the cloud backend, with `concurrency.max_sessions: 3` and C-02 uncounted so that at least two features are in flight at once. Nothing depends on anything; order is the supervisor's.

## 7. Deferred

- More capabilities — only if a later harness check needs a fresh issue to run against (an amendment, with its record; D-003 was the first).
- Nothing else: the project is deleted or archived when #350 closes (SCOPE), so nothing here is designed for later.
