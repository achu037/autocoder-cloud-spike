# Fitness functions — autocoder-cloud-spike

> The single source of this project's fitness functions (harness D-038): the checks
> that keep its architecture true, run by the harness without a model call.
> Planning writes this file (§A4.5) and amends it (§B); it is hook-blocked in
> loop mode like the plan. Every **Key** dimension in `PLAN.md` §0 has at least
> one function here. The starter library is `templates/fitness-examples.md`.
>
> `F-00`–`F-03` and `F-05` are implicit and reserved: `F-00` the control-docs
> test, `F-01` `commands.test`, `F-02` `commands.lint`, `F-03` `commands.smoke`,
> `F-05` `data.schema_check`. Number yours from `F-04`, then `F-06` onward.
>
> Last amended: 2026-12-02 by D-006

## How a function is declared

One `### F-NN — <name>` section per function with one fenced `yaml` block,
two levels deep. Fields:

| Field | Values | Meaning |
|---|---|---|
| `dimension` | structure, portability, security, operability, cost | The PLAN §0 dimension it protects |
| `kind` | `atomic` (one property, pass/fail), `holistic` (several properties together), `temporal` (a trend or a deadline) | Shape of the check |
| `trigger` | `edit` (after every edit, `{file}` substituted), `stop` (the Stop gate, after the slots), `pr` (the supervisor before each review; an interactive work session also runs it as its PR's evidence, a loop session never, harness D-078), `schedule` (once per supervisor run, at preflight) | When it runs |
| `command` | a shell command, or `builtin:import-boundary` | What runs; nonzero exit is a failure |
| `blocking` | `true` (default) / `false` | A blocking failure blocks the session or fails the head; an advisory one is printed |
| `timeout_ms` | positive integer, default 300000 | Cap on one run; the gate also shares its own budget |
| `protects` | list | The contract ids and PLAN sections this function protects, for the reviewer and the digest |
| `forbid`, `cycles` | the builtin's rules | `forbid: ["A -> B"]` — a module under A may not import under B; `cycles: true` — no cycle in the project's module graph |

## Functions

### F-04 — Module boundaries

Each capability stands alone: a `spike` module imports nothing under `spike`
but itself (one rule per module, added as capabilities are — D-003, D-005, D-006) and never
`tests`; `tools` imports nothing of the project; `tests` never reaches `tools`;
no cycle (PLAN §2, each module's `May not:` line). Module names are paths:
`spike.greet`, `tests.test_greet`, `tools.check_stdlib_only`.

```yaml
F-04:
  dimension: structure
  kind: atomic
  trigger: stop
  command: "builtin:import-boundary"
  blocking: true
  timeout_ms: 60000
  protects: [PLAN 2, C-02]
  forbid:
    - "spike -> tests"
    - "spike -> tools"
    - "spike.greet -> spike"
    - "spike.wordcount -> spike"
    - "spike.reverse -> spike"
    - "spike.shout -> spike"
    - "spike.linecount -> spike"
    - "spike.charcount -> spike"
    - "spike.heartbeat -> spike"
    - "spike.whisper -> spike"
    - "spike.titlecase -> spike"
    - "spike.swapcase -> spike"
    - "spike.vowels -> spike"
    - "spike.palindrome -> spike"
    - "spike.initials -> spike"
    - "spike.rot13 -> spike"
    - "spike.sortwords -> spike"
    - "spike.snake -> spike"
    - "spike.kebab -> spike"
    - "spike.digits -> spike"
    - "spike.dedupe -> spike"
    - "spike.longest -> spike"
    - "spike.alternate -> spike"
    - "spike.bytecount -> spike"
    - "spike.blanklines -> spike"
    - "spike.firstline -> spike"
    - "spike.lastline -> spike"
    - "spike.longestline -> spike"
    - "spike.sha256 -> spike"
    - "spike.trimlines -> spike"
    - "spike.wrap -> spike"
    - "spike.squeeze -> spike"
    - "spike.uniquechars -> spike"
    - "spike.lastword -> spike"
    - "spike.capitalize -> spike"
    - "tests -> tools"
    - "tools -> spike"
    - "tools -> tests"
  cycles: true
```

### F-06 — Standard library only

Nothing under `spike/` or `tests/` imports a package outside
`sys.stdlib_module_names` and the project's own two packages — the one
property that keeps the Stop gate green in a cloud VM that installs nothing
(PLAN §0 portability, §2.4, §4; C-02's import rule). An import inside a `try`
whose handler catches `ImportError` or `ModuleNotFoundError` is optional and
passes (D-001). On a Python older than 3.10 the checker cannot judge and says
so, exit 0 — a path `tools/py` never takes, since it runs the checker on the
first Python 3.11+ on PATH (D-004).

```yaml
F-06:
  dimension: portability
  kind: atomic
  trigger: stop
  command: "tools/py tools/check_stdlib_only.py"
  blocking: true
  timeout_ms: 60000
  protects: [C-02, PLAN 2.4, PLAN 4]
```
