# SCOPE — autocoder-cloud-spike

> **The current scope.** `docs/SPEC.md` is the birth record and never changes;
> this is what is in scope *now*. It changes only through a decision record —
> a planning amendment that moves a capability in or out names the record
> here. The plan-reviewer cites this file, not the spec, when it judges scope.
>
> Last amended: 2026-12-02 by D-006

## In scope

| Id | Capability | Since |
|---|---|---|
| CAP-1 | `spike.greet`: `greet(name)` returns `Hello, <name>!`; `python3 -m spike.greet <name>` prints it; a unittest the suite prints by id covers both | birth |
| CAP-2 | `spike.wordcount`: `count_words(text)` returns the number of whitespace-separated words; `python3 -m spike.wordcount <file>` prints the count for a file; a unittest the suite prints by id covers both | birth |
| CAP-3 | `spike.reverse`: `reverse_text(text)` returns the characters of `text` reversed; `python3 -m spike.reverse <text>` prints it; a unittest the suite prints by id covers both | D-003 |
| CAP-4 | `spike.shout`: `shout(text)` returns `text.upper()`; `python3 -m spike.shout <text>` prints it; a unittest the suite prints by id covers both | D-003 |
| CAP-5 | `spike.linecount`: `count_lines(text)` returns `len(text.splitlines())`; `python3 -m spike.linecount <file>` prints the count for a file; a unittest the suite prints by id covers both | D-003 |
| CAP-6 | `spike.charcount`: `count_chars(text)` returns `len(text)`; `python3 -m spike.charcount <file>` prints the count for a file; a unittest the suite prints by id covers both | D-003 |
| CAP-7 | `spike.heartbeat`: `heartbeat(seconds)` sleeps one second per beat and returns `["beat 1", …, "beat N"]`; `python3 -m spike.heartbeat <seconds>` prints them; a unittest the suite prints by id covers both, and twelve `SPIKE_LONG=1` slices of it are round 7a's 48-minute job | D-005 |
| CAP-8 | `spike.whisper`: `whisper(text)` returns `text.lower()`; `python3 -m spike.whisper <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-9 | `spike.titlecase`: `title_case(text)` returns `text.title()`; `python3 -m spike.titlecase <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-10 | `spike.swapcase`: `swap_case(text)` returns `text.swapcase()`; `python3 -m spike.swapcase <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-11 | `spike.vowels`: `count_vowels(text)` returns the number of characters of `text` that are in `aeiouAEIOU`; `python3 -m spike.vowels <text>` prints the count; a unittest the suite prints by id covers both | D-005 |
| CAP-12 | `spike.palindrome`: `is_palindrome(text)` returns `text == text[::-1]` — exact characters, no case folding, no stripping; `python3 -m spike.palindrome <text>` prints `yes` or `no`; a unittest the suite prints by id covers both | D-005 |
| CAP-13 | `spike.initials`: `initials(text)` returns the first character of each whitespace-separated word of `text`, upper-cased, joined with nothing; `python3 -m spike.initials <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-14 | `spike.rot13`: `rot13(text)` returns `codecs.encode(text, "rot_13")`; `python3 -m spike.rot13 <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-15 | `spike.sortwords`: `sort_words(text)` returns `" ".join(sorted(text.split()))`; `python3 -m spike.sortwords <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-16 | `spike.snake`: `snake_case(text)` returns `"_".join(text.lower().split())`; `python3 -m spike.snake <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-17 | `spike.kebab`: `kebab_case(text)` returns `"-".join(text.lower().split())`; `python3 -m spike.kebab <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-18 | `spike.digits`: `count_digits(text)` returns the number of characters of `text` for which `str.isdigit()` is true; `python3 -m spike.digits <text>` prints the count; a unittest the suite prints by id covers both | D-005 |
| CAP-19 | `spike.dedupe`: `dedupe_words(text)` returns the whitespace-separated words of `text` with every later exact repeat dropped, first occurrences kept in order, space-joined; `python3 -m spike.dedupe <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-20 | `spike.longest`: `longest_word(text)` returns the first whitespace-separated word of `text` of greatest length; `""` when there are none; `python3 -m spike.longest <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-21 | `spike.alternate`: `alternate_case(text)` returns `text` with the characters at even indexes lower-cased and at odd indexes upper-cased; `python3 -m spike.alternate <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-22 | `spike.bytecount`: `count_bytes(text)` returns `len(text.encode("utf-8"))`; `python3 -m spike.bytecount <file>` prints the count for a file; a unittest the suite prints by id covers both | D-005 |
| CAP-23 | `spike.blanklines`: `count_blank_lines(text)` returns the number of lines of `text.splitlines()` that are empty or whitespace only; `python3 -m spike.blanklines <file>` prints the count for a file; a unittest the suite prints by id covers both | D-005 |
| CAP-24 | `spike.firstline`: `first_line(text)` returns the first line of `text.splitlines()`; `""` when there are none; `python3 -m spike.firstline <file>` prints it for a file; a unittest the suite prints by id covers both | D-005 |
| CAP-25 | `spike.lastline`: `last_line(text)` returns the last line of `text.splitlines()`; `""` when there are none; `python3 -m spike.lastline <file>` prints it for a file; a unittest the suite prints by id covers both | D-005 |
| CAP-26 | `spike.longestline`: `longest_line(text)` returns the first line of `text.splitlines()` of greatest length; `""` when there are none; `python3 -m spike.longestline <file>` prints it for a file; a unittest the suite prints by id covers both | D-005 |
| CAP-27 | `spike.sha256`: `sha256_hex(text)` returns `hashlib.sha256(text.encode("utf-8")).hexdigest()`; `python3 -m spike.sha256 <file>` prints it for a file; a unittest the suite prints by id covers both | D-005 |
| CAP-28 | `spike.trimlines`: `trim_lines(text)` returns each line of `text.splitlines()` with its trailing whitespace removed, joined with `"\n"`; `python3 -m spike.trimlines <file>` prints it for a file; a unittest the suite prints by id covers both | D-005 |
| CAP-29 | `spike.wrap`: `wrap(text)` returns `"\n".join(textwrap.wrap(text, 20))`; `python3 -m spike.wrap <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-30 | `spike.squeeze`: `squeeze_spaces(text)` returns `" ".join(text.split())`; `python3 -m spike.squeeze <text>` prints it; a unittest the suite prints by id covers both | D-005 |
| CAP-31 | `spike.uniquechars`: `count_unique_chars(text)` returns `len(set(text))`; `python3 -m spike.uniquechars <text>` prints the count; a unittest the suite prints by id covers both | D-005 |
| CAP-32 | `spike.lastword`: `last_word(text)` returns the last whitespace-separated word of `text`; `""` when there are none; `python3 -m spike.lastword <text>` prints it; a unittest the suite prints by id covers both | D-006 |
| CAP-33 | `spike.capitalize`: `capitalize(text)` returns `text.capitalize()`; `python3 -m spike.capitalize <text>` prints it; a unittest the suite prints by id covers both | D-006 |

## Out of scope

- Any third-party Python package, runtime or dev dependency — the cloud environment installs nothing for this project · since birth
- Any feature beyond CAP-1–CAP-33 — the spike measures the harness, not the project · since birth; widened by D-003, D-005, D-006
- Branch protection, the GitHub App, the cloud environment, tasks and tokens — operator steps in #350, outside this repository · since birth
- Any plugin code — cloned from the private achu037/autocoder-harness by the environment, never vendored · since birth
- Keeping anything built here — deleted or archived when #350 closes · since birth

## Changed since birth

- D-003 — CAP-3, CAP-4, CAP-5, CAP-6 added: four more capabilities in C-02's shape, so a supervisor run has independent work to dispatch side by side. "Running the supervisor against this repository" leaves the out-of-scope list: the spike's second purpose is a watched `/autocoder-harness:run` on the cloud backend. "Any feature beyond CAP-1 and CAP-2" re-described as beyond CAP-1–CAP-6. No capability moved out.
- D-005 — CAP-7–CAP-31 added, all in C-02's shape, for round 7 of achu037/autocoder-harness#350 on the launcher route (harness #585): CAP-7 `spike.heartbeat` is the one feature whose verify steps run 48 minutes, so the launcher's nested job runs that long (7a); CAP-8–CAP-31 are three rungs of eight independent features for the concurrency ladder `max_cloud_sessions` 4 → 6 → 8 (7b), each rung released by closing one operator gate issue. "Any feature beyond CAP-1–CAP-6" re-described as beyond CAP-1–CAP-31. No capability moved out.
- D-006 — CAP-32, CAP-33 added, both in C-02's shape, for round 8 of achu037/autocoder-harness#350: two unblocked light features (#74, #75) so one supervisor run fires two cloud sessions on the launcher route and harness D-127's pricing of the cost marker can be read. "Any feature beyond CAP-1–CAP-31" re-described as beyond CAP-1–CAP-33. No capability moved out.
