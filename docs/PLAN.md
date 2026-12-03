# PLAN — autocoder-cloud-spike

> Amendable **only** through a planning conversation, and only with a decision
> record in `docs/decisions/` behind the change. Every section here is quotable:
> the contract registry names sections as contract owners, and the plan-reviewer
> cites them when it flags a violation. Keep section numbers stable — renumbering
> breaks every citation.
>
> Last amended: 2026-12-02 by D-006

## 0. Dimensions

| Dimension | Key / Relevant / Not | Why, in one sentence | Fitness functions |
|---|---|---|---|
| structure | Key | Every capability is its own file pair so that concurrent cloud sessions' diffs never overlap, and tests import code, never the reverse | F-04 |
| portability | Key | Everything the project runs must exist in a bare cloud VM: the standard library and nothing else, or the Stop gate fails for a reason the spike is not measuring | F-06 |
| security | Relevant | No token, trigger secret or credential may appear in any file; the keychain holds the tokens and `cloud.triggers` holds only ids — the harness's guards and the synopsis carry it, no function | — |
| operability | Relevant | The spike is observed through GitHub (claims, session comments, PRs), `supervisor/cloud_check.py` and, since D-003, the supervisor's `/status` and run digest, and since D-005 the launcher's cost marker and `.autocoder/state/runs/<run>.json`; all are the harness's, not this project's | — |
| cost | Relevant | Since D-005 the launcher's cost marker prices every cloud session and `budget.max_sessions_per_run: 40` caps a run; features are kept under ~30 lines so a session is short — except CAP-7, whose twelve `SPIKE_LONG=1` slices make one session's verify 48 minutes on purpose, round 7a's measurement; since D-006 round 8 reads whether harness D-127 prices every cloud session (`unpriced_sessions` 0) | — |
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
talks to anything outside the process: no network, no files written, no state —
and no clock, except `spike.heartbeat`, which sleeps (D-005).

```
shell ──> python3 -m spike.greet <name>      ──> spike.greet.main ──> greet()       ──> stdout
shell ──> python3 -m spike.wordcount <file>  ──> spike.wordcount.main ──> count_words() ──> stdout
shell ──> python3 -m spike.reverse <text>    ──> spike.reverse.main ──> reverse_text()  ──> stdout
shell ──> python3 -m spike.shout <text>      ──> spike.shout.main ──> shout()            ──> stdout
shell ──> python3 -m spike.linecount <file>  ──> spike.linecount.main ──> count_lines() ──> stdout
shell ──> python3 -m spike.charcount <file>  ──> spike.charcount.main ──> count_chars() ──> stdout
shell ──> python3 -m spike.heartbeat <seconds> ──> spike.heartbeat.main ──> heartbeat() ──> stdout   (CAP-7, D-005: sleeps)
shell ──> python3 -m spike.<module> <text|file> ──> spike.<module>.main ──> <fn>()      ──> stdout   (CAP-8–CAP-33, D-005, D-006: §2.1's table)
tools/py -m unittest discover -s tests -t .  ──> tests.test_<module>, one per capability ──> spike.*
```

## 2. Module boundaries

### 2.1 spike package

- **Owns:** the thirty-three capabilities (CAP-1–CAP-33), each in its own module; the `python3 -m spike.<module>` command-line convention.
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
  - `spike.heartbeat.heartbeat(seconds: int, sleep: Callable[[float], None] = time.sleep) -> list[str]` — calls `sleep(1.0)` once before each beat and returns `["beat 1", …, "beat <seconds>"]`; `[]` for 0 or less, sleeping never; pure given `sleep`, and the default is the real `time.sleep` (D-005).
  - `spike.heartbeat.main(argv: list[str] | None = None) -> int` — with one argument that is a non-negative integer, prints each line of `heartbeat(int(argv[0]))` after they complete and returns 0; no argument, or one `int()` rejects or that is negative → `usage: python3 -m spike.heartbeat <seconds>` on stderr, returns 2.
  - The twenty-six capabilities of D-005 and D-006 (CAP-8–CAP-33) take the two shapes above — `<text>`: `main` prints `<fn>(argv[0])`, 0/2, as `reverse.main`; `<file>`: `main` reads `argv[0]` as UTF-8 and prints `<fn>(text)`, 0/2/1, as `linecount.main` — a `bool` printed as `yes`/`no`, an `int` as digits, a `str` as is:

| CAP | Module | Function | Returns | Argument |
|---|---|---|---|---|
| CAP-8 | `spike.whisper` | `whisper(text: str) -> str` | `text.lower()` | `<text>` (rung 4) |
| CAP-9 | `spike.titlecase` | `title_case(text: str) -> str` | `text.title()` | `<text>` (rung 4) |
| CAP-10 | `spike.swapcase` | `swap_case(text: str) -> str` | `text.swapcase()` | `<text>` (rung 4) |
| CAP-11 | `spike.vowels` | `count_vowels(text: str) -> int` | the number of characters of `text` that are in `aeiouAEIOU` | `<text>` (rung 4) |
| CAP-12 | `spike.palindrome` | `is_palindrome(text: str) -> bool` | `text == text[::-1]` — exact characters, no case folding, no stripping | `<text>` (rung 4) |
| CAP-13 | `spike.initials` | `initials(text: str) -> str` | the first character of each whitespace-separated word of `text`, upper-cased, joined with nothing | `<text>` (rung 4) |
| CAP-14 | `spike.rot13` | `rot13(text: str) -> str` | `codecs.encode(text, "rot_13")` | `<text>` (rung 4) |
| CAP-15 | `spike.sortwords` | `sort_words(text: str) -> str` | `" ".join(sorted(text.split()))` | `<text>` (rung 4) |
| CAP-16 | `spike.snake` | `snake_case(text: str) -> str` | `"_".join(text.lower().split())` | `<text>` (rung 6) |
| CAP-17 | `spike.kebab` | `kebab_case(text: str) -> str` | `"-".join(text.lower().split())` | `<text>` (rung 6) |
| CAP-18 | `spike.digits` | `count_digits(text: str) -> int` | the number of characters of `text` for which `str.isdigit()` is true | `<text>` (rung 6) |
| CAP-19 | `spike.dedupe` | `dedupe_words(text: str) -> str` | the whitespace-separated words of `text` with every later exact repeat dropped, first occurrences kept in order, space-joined | `<text>` (rung 6) |
| CAP-20 | `spike.longest` | `longest_word(text: str) -> str` | the first whitespace-separated word of `text` of greatest length; `""` when there are none | `<text>` (rung 6) |
| CAP-21 | `spike.alternate` | `alternate_case(text: str) -> str` | `text` with the characters at even indexes lower-cased and at odd indexes upper-cased | `<text>` (rung 6) |
| CAP-22 | `spike.bytecount` | `count_bytes(text: str) -> int` | `len(text.encode("utf-8"))` | `<file>` (rung 6) |
| CAP-23 | `spike.blanklines` | `count_blank_lines(text: str) -> int` | the number of lines of `text.splitlines()` that are empty or whitespace only | `<file>` (rung 6) |
| CAP-24 | `spike.firstline` | `first_line(text: str) -> str` | the first line of `text.splitlines()`; `""` when there are none | `<file>` (rung 8) |
| CAP-25 | `spike.lastline` | `last_line(text: str) -> str` | the last line of `text.splitlines()`; `""` when there are none | `<file>` (rung 8) |
| CAP-26 | `spike.longestline` | `longest_line(text: str) -> str` | the first line of `text.splitlines()` of greatest length; `""` when there are none | `<file>` (rung 8) |
| CAP-27 | `spike.sha256` | `sha256_hex(text: str) -> str` | `hashlib.sha256(text.encode("utf-8")).hexdigest()` | `<file>` (rung 8) |
| CAP-28 | `spike.trimlines` | `trim_lines(text: str) -> str` | each line of `text.splitlines()` with its trailing whitespace removed, joined with `"\n"` | `<file>` (rung 8) |
| CAP-29 | `spike.wrap` | `wrap(text: str) -> str` | `"\n".join(textwrap.wrap(text, 20))` | `<text>` (rung 8) |
| CAP-30 | `spike.squeeze` | `squeeze_spaces(text: str) -> str` | `" ".join(text.split())` | `<text>` (rung 8) |
| CAP-31 | `spike.uniquechars` | `count_unique_chars(text: str) -> int` | `len(set(text))` | `<text>` (rung 8) |
| CAP-32 | `spike.lastword` | `last_word(text: str) -> str` | the last whitespace-separated word of `text`; `""` when there are none | `<text>` (round 8, D-006) |
| CAP-33 | `spike.capitalize` | `capitalize(text: str) -> str` | `text.capitalize()` | `<text>` (round 8, D-006) |
- **May not:** import `tests`; import any module outside the standard library; import a sibling module of `spike` (each capability stands alone — no `spike.<module>` imports another `spike` module; F-04 names each).
- **Contracts owned:** C-02

### 2.2 tests

- **Owns:** the unit tests, one module per capability, and the harness's control-documents test.
- **Paths:** `tests/**`
- **Public surface:** `tests/test_<module>.py`, one `unittest.TestCase` class named `<Module>Tests` per module, every test method `test_*`; `tests/__init__.py` empty so discovery names tests `tests.test_<module>.<Module>Tests.test_<name>`. `tests/test_control_docs.py` is the harness's F-00 (harness D-040), amended only in planning. `tests/test_heartbeat.py`'s `test_long_slice_01` … `test_long_slice_12` are skipped unless `SPIKE_LONG=1` — round 7a's long job, run only by its issue's verify steps (D-005). `tests/test_package.py` pins C-02's rule that `spike/__init__.py` holds no statement by parsing the file — never by reading the package namespace, which the import system fills (D-002); amended only in planning.
- **May not:** reach the network or the clock — except the twelve `SPIKE_LONG`-gated slices of `tests/test_heartbeat.py`, which run `heartbeat`'s real `time.sleep` (D-005), and no test file writes `sleep(` itself; import anything outside the standard library and `spike`, except optionally under `except ImportError` (D-001); write files outside `tempfile`.
- **Contracts owned:** none (the convention is C-02's).

### 2.3 harness configuration

- **Owns:** `.autocoder/config.yml` (the harness's switches and this project's commands — `always_on.enabled: true` above all), `.github/workflows/autocoder.yml` (the scaffolded CI, which reads the config), `.claude/settings.json` (narrow allow rules), `tools/check_stdlib_only.py` (the F-06 checker), `tools/py` (the interpreter chooser — the first Python 3.11+ on PATH, D-004).
- **Paths:** `.autocoder/**`, `.github/**`, `.claude/**`, `tools/**`
- **Public surface:** the config keys the cloud tasks, `supervisor/cloud_fire.py` and, since D-003, the supervisor read — `always_on.enabled`, `sessions.backend`, `cloud.triggers.{author,fixer,probe,test_author}`, `concurrency.{max_sessions,max_per_contract,uncounted_contracts}`, `budget.max_sessions_per_run`, `merge.*`, `commands.*`, `project.rigor`, and since D-005 the launcher route's `cloud.launcher_triggers`, `concurrency.max_cloud_sessions` (8 since D-006, the ladder's last clean rung) and `budget.usage_share` (harness D-122) and the long job's `timeouts.session_ms` and `cloud.progress_deadline_ms`; and `tools/py <args>`, which every `commands.*` slot runs its Python through.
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

- **Errors that cross boundaries:** none. A missing argument is a usage line and exit 2, inside `main`; an unreadable file in a file-reading `main` — `spike.wordcount.main`, `spike.linecount.main`, `spike.charcount.main`, and the `main` of each `<file>` capability in §2.1's table (D-005) — is its `OSError` message on stderr and exit 1, inside `main` (D-003). Nothing propagates out of a module.
- **Rollout and feature flags:** none — the project does not deploy. The harness's own switch, `always_on.enabled: true`, is set at birth and changed by no session (contract C-01).
- **Probers:** none in this repository — the spike's probers are `supervisor/cloud_check.py` (achu037/autocoder-harness#350 step 5) and, since D-003, the supervisor's own reads of the claim, the PR and the branch head.
- **Concurrency:** every feature declares C-02, so C-02 is in `concurrency.uncounted_contracts` (harness D-112) — counting it under `max_per_contract: 1` would run the queue one feature at a time. Features are disjoint by construction (one module and one test module each; `spike/__init__.py` and `tests/__init__.py` are never touched), so running them together conflicts on no file. `max_sessions: 3` is two cloud work sessions beside one local review — contract C-01. Since D-005 every cloud fire goes to the launcher task (harness D-122) and `concurrency.max_cloud_sessions` caps the cloud sessions in flight while `max_sessions` bounds the local reviews; round 7b ladders it 4 → 6 → 8, one supervisor run per rung, each rung's eight features `Blocked by:` one operator gate issue the operator closes before that run (harness D-022) — the first rung whose run records `cloud_did_not_run > 0` names the account's ceiling, and the last clean rung is written back as the cap (harness #585). Round 7b's three rungs all came back clean (`cloud_did_not_run` 0 at 4, 6 and 8), so D-006 wrote 8 back as the cap — contract C-01 — and the key is planning's again.
- **Long jobs** (D-005): one feature, CAP-7, exists so that a nested cloud job runs 45+ minutes. Its wall-clock lives in twelve test slices gated by `SPIKE_LONG=1`, so `commands.test`, the Stop gate, the review host and CI never pay it; only the feature's own verify steps do — four minutes a slice, because one Bash call inside the nested session is capped at ten. `timeouts.session_ms` (120 min) and `cloud.progress_deadline_ms` (90 min) are sized for its silence and stay afterwards: a short feature is never hurt by a long ceiling.
- **Secrets:** no file in this repository holds a token or credential; `cloud.triggers` holds trigger ids only, and the bearer tokens live in the macOS keychain (harness D-104) — contract C-01.
- **Standard library only:** no `requirements*.txt`, `pyproject.toml` or any other manifest exists; `tools/check_stdlib_only.py` (F-06) fails any import outside the standard library and this project unless it is guarded by `except ImportError` (D-001) — contract C-02.
- **Logging, retries, time zones, idempotency:** nothing to say — no I/O beyond stdout and stderr.

Configuration is code: a feature that changes a deploy or configuration file
(`gates.config_globs`) carries a `[test]` verify step whose text names it a
smoke test — the word "smoke" in it — or planning cannot stamp it
(harness D-055). No feature of this project changes one.

## 5. Testing strategy

- **Unit:** every public function and every `main`, with `unittest`; "fast" means the whole suite in well under a second with `SPIKE_LONG` unset — set, `tests/test_heartbeat.py` runs 48 minutes, and only CAP-7's verify steps set it (D-005). A CLI is tested by calling `main([...])` with stdout and stderr captured via `contextlib.redirect_stdout`/`redirect_stderr`, never by spawning a process.
- **Integration:** none — there is nothing to integrate.
- **End to end:** the smoke path is the spike itself — a cloud session delivering a feature's PR — observed by `cloud_check.py`, outside this repository.
- **Test command:** `tools/py -m unittest discover -s tests -t .` — `commands.test`; `tools/py -m unittest discover -s tests -t . -v` — `commands.test_verbose`, which prints ids as `test_<name> (tests.test_<module>.<Module>Tests.test_<name>)` on Python 3.11+ (SPEC Q1).
- **Interpreter floor:** Python 3.11 or later, on every host that runs `commands.*` — the cloud VM (3.11), CI (3.12) and the supervisor's review host (whose `python3` is 3.9). §2.1's `main(argv: list[str] | None = None)` does not import below 3.10, and below 3.11 `-v` does not print the dotted ids the verify steps name (SPEC Q1, answered: the cloud VM runs 3.11.18). So no command runs bare `python3`: each runs `tools/py`, which execs the first of `python3`, `python3.11`–`python3.14` on PATH that is 3.11+ and fails naming this floor when none is. A suite run on an older interpreter is not evidence for any verify step; `from __future__ import annotations` is permitted in a module but never required (D-004).
- **Fixtures:** none shared; `spike.heartbeat`'s fast tests inject `sleep=` a recording callable (D-005); each file-reading `main` (`wordcount`, `linecount`, `charcount`, and D-005's `<file>` capabilities in §2.1's table) is tested against a `tempfile.NamedTemporaryFile` and a path inside a `tempfile.TemporaryDirectory` that does not exist.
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
4. D-005: round 7 of achu037/autocoder-harness#350 on the launcher route (harness #585). **7a** — `spike.heartbeat` (CAP-7, #18) alone, the one unblocked feature: its twelve `SPIKE_LONG=1` slices make the launcher's nested job run 48+ minutes; read the cost marker on #18 (`duration_ms` ≥ 2 700 000, `exit=0`). **7b** — three rungs of eight independent features, CAP-8–CAP-15 `Blocked by:` #19, CAP-16–CAP-23 by #20, CAP-24–CAP-31 by #21; the operator closes a gate, sets `concurrency.max_cloud_sessions` to 4, 6, 8 and runs the supervisor once per rung, reading `.autocoder/state/runs/<run>.json` and `usage.json` as #585 says.
5. D-006: round 8 of achu037/autocoder-harness#350 — `spike.lastword` (CAP-32, #74) and `spike.capitalize` (CAP-33, #75), both unblocked, one supervisor run with no config change; read `.autocoder/state/runs/<run>.json` (`unpriced_sessions`, `per_feature[].model`), `usage.json` (`source: cloud#N`) and the run log for harness D-127's hypothesis.

## 7. Deferred

- More capabilities — only if a later harness check needs a fresh issue to run against (an amendment, with its record; D-003, D-005 and D-006 so far).
- Nothing else: the project is deleted or archived when #350 closes (SCOPE), so nothing here is designed for later.
