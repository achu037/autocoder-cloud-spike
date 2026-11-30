# SCOPE — autocoder-cloud-spike

> **The current scope.** `docs/SPEC.md` is the birth record and never changes;
> this is what is in scope *now*. It changes only through a decision record —
> a planning amendment that moves a capability in or out names the record
> here. The plan-reviewer cites this file, not the spec, when it judges scope.
>
> Last amended: 2026-11-30 by D-003

## In scope

| Id | Capability | Since |
|---|---|---|
| CAP-1 | `spike.greet`: `greet(name)` returns `Hello, <name>!`; `python3 -m spike.greet <name>` prints it; a unittest the suite prints by id covers both | birth |
| CAP-2 | `spike.wordcount`: `count_words(text)` returns the number of whitespace-separated words; `python3 -m spike.wordcount <file>` prints the count for a file; a unittest the suite prints by id covers both | birth |
| CAP-3 | `spike.reverse`: `reverse_text(text)` returns the characters of `text` reversed; `python3 -m spike.reverse <text>` prints it; a unittest the suite prints by id covers both | D-003 |
| CAP-4 | `spike.shout`: `shout(text)` returns `text.upper()`; `python3 -m spike.shout <text>` prints it; a unittest the suite prints by id covers both | D-003 |
| CAP-5 | `spike.linecount`: `count_lines(text)` returns `len(text.splitlines())`; `python3 -m spike.linecount <file>` prints the count for a file; a unittest the suite prints by id covers both | D-003 |
| CAP-6 | `spike.charcount`: `count_chars(text)` returns `len(text)`; `python3 -m spike.charcount <file>` prints the count for a file; a unittest the suite prints by id covers both | D-003 |

## Out of scope

- Any third-party Python package, runtime or dev dependency — the cloud environment installs nothing for this project · since birth
- Any feature beyond CAP-1–CAP-6 — the spike measures the harness, not the project · since birth; widened by D-003
- Branch protection, the GitHub App, the cloud environment, tasks and tokens — operator steps in #350, outside this repository · since birth
- Any plugin code — cloned from the private achu037/autocoder-harness by the environment, never vendored · since birth
- Keeping anything built here — deleted or archived when #350 closes · since birth

## Changed since birth

- D-003 — CAP-3, CAP-4, CAP-5, CAP-6 added: four more capabilities in C-02's shape, so a supervisor run has independent work to dispatch side by side. "Running the supervisor against this repository" leaves the out-of-scope list: the spike's second purpose is a watched `/autocoder-harness:run` on the cloud backend. "Any feature beyond CAP-1 and CAP-2" re-described as beyond CAP-1–CAP-6. No capability moved out.
