# SCOPE — autocoder-cloud-spike

> **The current scope.** `docs/SPEC.md` is the birth record and never changes;
> this is what is in scope *now*. It changes only through a decision record —
> a planning amendment that moves a capability in or out names the record
> here. The plan-reviewer cites this file, not the spec, when it judges scope.
>
> Last amended: 2026-11-26 by birth

## In scope

| Id | Capability | Since |
|---|---|---|
| CAP-1 | `spike.greet`: `greet(name)` returns `Hello, <name>!`; `python3 -m spike.greet <name>` prints it; a unittest the suite prints by id covers both | birth |
| CAP-2 | `spike.wordcount`: `count_words(text)` returns the number of whitespace-separated words; `python3 -m spike.wordcount <file>` prints the count for a file; a unittest the suite prints by id covers both | birth |

## Out of scope

- Any third-party Python package, runtime or dev dependency — the cloud environment installs nothing for this project · since birth
- Any feature beyond CAP-1 and CAP-2 — the spike measures the harness, not the project · since birth
- Running the supervisor against this repository — #350 fires the cloud tasks by hand · since birth
- Branch protection, the GitHub App, the cloud environment, tasks and tokens — operator steps in #350, outside this repository · since birth
- Any plugin code — cloned from the private achu037/autocoder-harness by the environment, never vendored · since birth
- Keeping anything built here — deleted or archived when #350 closes · since birth

## Changed since birth

- none
