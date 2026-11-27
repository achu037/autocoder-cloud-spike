"""The control documents agree with each other and with the issues (D-040).

Copied to `tests/test_control_docs.py` at project birth by the planning
conversation. pytest collects it; `python3 tests/test_control_docs.py` runs
the same checks without pytest and exits 1 on any failure — the Stop gate
runs it that way as the implicit fitness function F-00, and `doctor` reports
it. Standard library only. Every check reads from the git root, where the
harness's `.autocoder/` lives.

Edit it as the project's own: a check that does not apply is removed in a
planning conversation, with the decision record saying why. A control
document that cites one of the harness's own records writes it as
`harness D-NNN`, so the citation check knows it is not this project's. A
record's `## Supersedes` section supersedes nothing when its first line begins
"Nothing" — what follows is commentary — and otherwise every record it names
(harness D-067).
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = next(
    (
        p
        for p in [Path(__file__).resolve().parent, *Path(__file__).resolve().parents]
        if (p / ".autocoder").is_dir()
    ),
    Path(__file__).resolve().parents[1],
)
DOCS = ROOT / "docs"
CONTROL_DOCS = (
    "docs/PLAN.md",
    "docs/SCOPE.md",
    "docs/SYNOPSIS.md",
    "docs/contracts.md",
    "docs/fitness.md",
    "CLAUDE.md",
)
RESERVED_FITNESS = {"F-00", "F-01", "F-02", "F-03", "F-05"}
DEFAULT_SYNOPSIS_MAX_LINES = 80

_SECTION_RE = re.compile(r"^###\s+(C-\d{2,})\s*[—–-]+\s*(.+?)\s*$", re.MULTILINE)
_FENCE_RE = re.compile(r"```(?:yaml|yml)?[ \t]*\n(.*?)\n[ \t]*```", re.DOTALL)
_ANY_FENCE_RE = re.compile(r"^[ \t]*```.*?^[ \t]*```[^\n]*$", re.MULTILINE | re.DOTALL)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
_FAN_OUT_TABLE_RE = re.compile(
    r"^##\s+Fan-out\s*$|^\|\s*Contract\s*\|\s*Fan-out\s*\|", re.MULTILINE | re.IGNORECASE
)
_OWNER_RE = re.compile(r"owner section[*_ \t]*:[*_ \t]*PLAN\s*§\s*([\d.]+)", re.IGNORECASE)
_TOUCHES_RE = re.compile(r"^\s*#*\s*touches:\s*\[?([^\]\n]*)\]?", re.IGNORECASE | re.MULTILINE)
_CONTRACT_ID_RE = re.compile(r"C-\d+", re.IGNORECASE)
_FITNESS_HEAD_RE = re.compile(r"^###\s+(F-\S+)", re.MULTILINE)
# A project's own record; `harness D-NNN` cites the plugin's record, not the project's.
_D_CITE_RE = re.compile(r"(?<!harness )\bD-(\d{3})\b")
_PA_CITE_RE = re.compile(r"(?<!harness )\bPA-(\d{3})\b")
_PLACEHOLDERS = (
    r"<project name>",
    r"<YYYY-MM-DD>",
    r"\bC-0N\b",
    r"AD-<N>-<K>",
    r"\bD-NNN\b",
    r"\bF-NN\b",
    r"E-<issue>-<n>",
    r"<[a-z][a-z0-9 ,.'/-]{2,}>",
    r"<…>",
)


def read(rel):
    path = ROOT / rel
    return path.read_text(encoding="utf-8") if path.is_file() else None


def _without_fences(text):
    return _ANY_FENCE_RE.sub("", text or "")


def _prose(text):
    """Text outside fenced blocks and inline code spans."""
    return _INLINE_CODE_RE.sub("", _without_fences(text))


def _block(text):
    """`(top key, mapping)` of a two-level yaml block — scalars and lists."""
    top, mapping, list_key = None, {}, None
    for raw in text.splitlines():
        line = raw.split(" #")[0].rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indented = line[:1].isspace()
        stripped = line.strip()
        if indented and stripped.startswith("- ") and list_key:
            mapping.setdefault(list_key, []).append(stripped[2:].strip("\"'"))
            continue
        if ":" not in stripped:
            continue
        key, _, value = stripped.partition(":")
        key, value = key.strip(), value.strip()
        if not indented:
            top = top or key
            list_key = None
            continue
        if value.startswith("[") and value.endswith("]"):
            mapping[key] = [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()]
            list_key = None
        elif value == "":
            mapping[key] = []
            list_key = key
        else:
            mapping[key] = value.strip("\"'")
            list_key = None
    return top, mapping


def contracts():
    """`{id: {"owner": "3.1" | None, "paths": [...], "tests": [...]}}` from docs/contracts.md."""
    text = read("docs/contracts.md") or ""
    out = {}
    sections = list(_SECTION_RE.finditer(text))
    for index, head in enumerate(sections):
        cid = head.group(1).upper()
        end = sections[index + 1].start() if index + 1 < len(sections) else len(text)
        body = text[head.end() : end]
        owner = _OWNER_RE.search(body)
        paths, tests = [], []
        for fence in _FENCE_RE.finditer(body):
            top, mapping = _block(fence.group(1))
            if top and top.upper() == cid:
                paths = mapping["paths"] if isinstance(mapping.get("paths"), list) else []
                tests = mapping["tests"] if isinstance(mapping.get("tests"), list) else []
                break
        out[cid] = {
            "owner": owner.group(1).rstrip(".") if owner else None,
            "paths": paths,
            "tests": tests,
        }
    return out


def _glob_to_re(pattern):
    out, i = [], 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif pattern[i] == "*":
            out.append("[^/]*")
            i += 1
        elif pattern[i] == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return "".join(out)


def glob_matches(pattern, rel):
    """Whether the glob `pattern` owns the tracked path `rel` — the grammar
    hooks/_contracts.py reads (C-02): only a literal leading `./` is ignored,
    so `.github/**` owns a workflow."""
    pattern = pattern.strip()
    while pattern.startswith("./"):
        pattern = pattern[2:]
    if pattern.endswith("/**") and rel == pattern[:-3]:
        return True
    return re.fullmatch(_glob_to_re(pattern), rel) is not None


def tracked_files():
    try:
        result = subprocess.run(
            ["git", "ls-files"], cwd=str(ROOT), capture_output=True, text=True, timeout=30
        )
    except (OSError, subprocess.TimeoutExpired):
        return []
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def open_issue_bodies():
    """The open harness issues' bodies, or None when `gh` cannot answer."""
    if not shutil.which("gh"):
        return None
    try:
        result = subprocess.run(
            [
                "gh",
                "issue",
                "list",
                "--label",
                "autocoder",
                "--state",
                "open",
                "--limit",
                "200",
                "--json",
                "number,body",
            ],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=25,
        )
        if result.returncode != 0:
            return None
        return [(int(i["number"]), i.get("body") or "") for i in json.loads(result.stdout)]
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError):
        return None


def all_issue_bodies():
    """Every harness issue's body, open and closed, or None when `gh` cannot
    answer — what a capability can be satisfied by (harness D-054)."""
    if not shutil.which("gh"):
        return None
    try:
        result = subprocess.run(
            [
                "gh",
                "issue",
                "list",
                "--label",
                "autocoder",
                "--state",
                "all",
                "--limit",
                "1000",
                "--json",
                "number,body",
            ],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=25,
        )
        if result.returncode != 0:
            return None
        return [(int(i["number"]), i.get("body") or "") for i in json.loads(result.stdout)]
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError):
        return None


def synopsis_cap():
    text = read(".autocoder/config.yml") or ""
    found = re.search(r"^\s*synopsis_max_lines:\s*(\d+)", text, re.MULTILINE)
    return int(found.group(1)) if found else DEFAULT_SYNOPSIS_MAX_LINES


# ------------------------------------------------------------------ checks


def check_touches_ids_exist():
    bodies = open_issue_bodies()
    if bodies is None:
        return None  # skipped: gh absent or failing
    registry = set(contracts())
    bad = []
    for number, body in bodies:
        found = _TOUCHES_RE.search(body)
        for raw in _CONTRACT_ID_RE.findall(found.group(1)) if found else []:
            if raw.upper() not in registry:
                bad.append(f"#{number} touches {raw.upper()}")
    return bad


def check_owner_sections_exist():
    plan = read("docs/PLAN.md") or ""
    headings = set(re.findall(r"^#{2,3}\s+(\d+(?:\.\d+)*)\.?\s", plan, re.MULTILINE))
    return [
        f"{cid} names PLAN §{c['owner']}, which does not exist"
        for cid, c in contracts().items()
        if c["owner"] is not None and c["owner"] not in headings
    ]


def check_paths_match_a_file():
    """Only for a contract code already embodies — one with `tests:`; a
    contract with none is a surface no code yet embodies (D-039), and its
    globs name where that code will go."""
    files = tracked_files()
    return [
        f"{cid} paths {pattern!r} matches no tracked file"
        for cid, c in contracts().items()
        if c["tests"]
        for pattern in c["paths"]
        if not any(glob_matches(pattern, f) for f in files)
    ]


def check_fitness_ids():
    text = read("docs/fitness.md")
    if text is None:
        return []
    ids = _FITNESS_HEAD_RE.findall(text)
    bad = [f"{i} is not an F-NN id" for i in ids if not re.fullmatch(r"F-\d{2,}", i)]
    bad += [f"{i} is reserved for an implicit function" for i in ids if i in RESERVED_FITNESS]
    bad += [f"{i} is defined twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    return bad


def check_synopsis_within_cap():
    text = read("docs/SYNOPSIS.md")
    if text is None:
        return []
    lines, cap = len(text.splitlines()), synopsis_cap()
    return [f"docs/SYNOPSIS.md is {lines} lines (cap {cap})"] if lines > cap else []


def check_claude_md_short():
    text = read("CLAUDE.md")
    if text is None:
        return []
    lines = len(text.splitlines())
    return [f"CLAUDE.md is {lines} lines (under 60 expected)"] if lines >= 60 else []


def check_no_placeholders():
    bad = []
    for rel in CONTROL_DOCS:
        text = read(rel)
        if text is None:
            continue
        prose = _prose(text)
        for pattern in _PLACEHOLDERS:
            for found in re.finditer(pattern, prose):
                bad.append(f"{rel}: placeholder {found.group(0)!r}")
    return bad


def check_cited_records_exist():
    """Every `D-NNN` and `PA-NNN` a control document cites has its record file
    (harness D-108 item 5 for `PA-`)."""
    folder = DOCS / "decisions"
    bad = []
    for prefix, cite in (("D-", _D_CITE_RE), ("PA-", _PA_CITE_RE)):
        existing = (
            {p.name[len(prefix) : len(prefix) + 3] for p in folder.glob(f"{prefix}*.md")}
            if folder.is_dir()
            else set()
        )
        for rel in CONTROL_DOCS:
            text = read(rel)
            if text is None:
                continue
            for number in sorted(set(cite.findall(_prose(text)))):
                if number not in existing:
                    bad.append(f"{rel} cites {prefix}{number}, which does not exist")
    return bad


_QUALIFIER_RE = re.compile(
    r"\bpoints?\s+\d|§\s*\d|\bitems?\s+\d|\bin part\b|\bpartly\b|\bpartial(?:ly)?\b"
    r"|\bonly\b|D-\d{3}['’]s|\bas\s+\w",
    re.IGNORECASE,
)


def _supersedes_ids(text):
    """The `D-NNN` ids a record supersedes whole — that record's Status must
    say it is superseded. Those its `## Supersedes` section mentions bare, plus
    every id on a `Supersedes:` metadata line (bare by definition); a mention
    whose clause (between `;`, `.` and line breaks) carries a qualifier —
    `point 2`, `§4`, `item 3`, `in part`, `partly`, `partial(ly)`, `only`, a
    possessive `D-NNN's`, `as …` — amends instead and needs no Status mark. A
    section whose first non-blank line begins with "Nothing" supersedes
    nothing — what follows is commentary ("Nothing. Extends D-028" cites, it
    does not supersede). The same grammar as `hooks/_decisions.py` (harness
    D-067, D-074)."""
    section = re.search(r"^##\s+Supersedes\s*\n(.*?)(?=^##\s|\Z)", text, re.MULTILINE | re.DOTALL)
    body = section.group(1) if section else ""
    first = next((line.strip() for line in body.splitlines() if line.strip()), "")
    if first.lstrip("-*_`> ").lower().startswith("nothing"):
        body = ""
    bare = "\n".join(c for c in re.split(r"[;.\n]", body) if not _QUALIFIER_RE.search(c))
    line = re.search(r"supersedes[*_ \t]*:[*_ \t]*([^\n]*)", text, re.IGNORECASE)
    return set(re.findall(r"\bD-\d{3}\b", bare + "\n" + (line.group(1) if line else "")))


def check_superseded_records_marked():
    folder = DOCS / "decisions"
    if not folder.is_dir():
        return []
    records = {p.name[:5]: p for p in folder.glob("D-*.md")}
    bad = []
    for rid, path in sorted(records.items()):
        for old in sorted(_supersedes_ids(path.read_text(encoding="utf-8")) - {rid}):
            target = records.get(old)
            if target is None:
                bad.append(f"{rid} supersedes {old}, which does not exist")
            elif not re.search(
                r"status[*_ \t]*:.*supersed", target.read_text(encoding="utf-8"), re.IGNORECASE
            ):
                bad.append(f"{rid} supersedes {old}, whose Status does not say so")
    return bad


_RECORD_ID_RE = re.compile(r"^(D-\d{3}|PA-\d{3}|AD-\d+(?:-\d+)?)\b")
_INDEX_ROW_RE = re.compile(
    r"^\|\s*(D-\d{3}|PA-\d{3}|AD-\d+(?:-\d+)?)\s*\|([^|]*)\|([^|]*)\|", re.MULTILINE
)
# AD-370-1: the records planning commits with INDEX, so each needs its row
_HUMAN_INDEXED = ("D-", "PA-")
_STATUS_FIELD_RE = re.compile(
    r"^[ \t]*[-*][ \t]*\*\*Status:\*\*[ \t]*(.*)$", re.MULTILINE | re.IGNORECASE
)
_AMENDED_FIELD_RE = re.compile(
    r"^[ \t]*[-*][ \t]*\*\*Amended by:\*\*[ \t]*(.*)$", re.MULTILINE | re.IGNORECASE
)


# AD-91-2: the expected Status cell, built as render() writes it
def _index_status(text):
    """The Status cell `hooks/_decisions.py --index` writes for a record's
    text: its `Status:` value, then ` · amended by D-NNN, …` when it has an
    `Amended by:` line (harness D-074); `unknown` when it has no Status."""
    status = _STATUS_FIELD_RE.search(text)
    value = (
        status.group(1).replace("`", "").strip().strip("*").strip() if status else ""
    ) or "unknown"
    amended = _AMENDED_FIELD_RE.search(text)
    ids = sorted(set(re.findall(r"\bD-\d{3}\b", amended.group(1)))) if amended else []
    if ids:
        value += " · amended by " + ", ".join(ids)
    return " ".join(value.replace("|", "/").split())


def check_index_matches_records():
    """`docs/decisions/INDEX.md`, when it exists, has a row for every human
    `D-NNN` record and every approver `PA-NNN` record (harness D-108 item 5)
    and no row without a record, each with the record's status
    (harness D-048). An agent brief a work session filed has no row until
    planning's next `_decisions.py --flip --index` — the session cannot write
    the index, so its brief is never its failure. An absent index is not
    checked."""
    folder = DOCS / "decisions"
    index = read("docs/decisions/INDEX.md")
    if index is None or not folder.is_dir():
        return []
    statuses = {}
    for path in folder.glob("*.md"):
        found = _RECORD_ID_RE.match(path.name)
        if not found:
            continue
        statuses[found.group(1)] = _index_status(path.read_text(encoding="utf-8"))
    rows = {rid: " ".join(status.split()) for rid, _title, status in _INDEX_ROW_RE.findall(index)}
    bad = [
        f"{rid} has no row in docs/decisions/INDEX.md"
        for rid in sorted(set(statuses) - set(rows))
        if rid.startswith(_HUMAN_INDEXED)
    ]
    bad += [
        f"docs/decisions/INDEX.md lists {rid}, which has no record"
        for rid in sorted(set(rows) - set(statuses))
    ]
    bad += [
        f"docs/decisions/INDEX.md says {rid} is {rows[rid]!r}, its record says {statuses[rid]!r}"
        for rid in sorted(set(rows) & set(statuses))
        if rows[rid] != statuses[rid]
    ]
    if bad:
        bad.append('regenerate it: python3 "$PLUGIN_ROOT/hooks/_decisions.py" --flip --index')
    return bad


_SCOPE_CAP_RE = re.compile(r"^\|\s*(CAP-\d+)\s*\|", re.MULTILINE)
_SATISFIES_RE = re.compile(r"^[\s#*_-]*Satisfies[*_]*:[*_]*\s*(.*)$", re.IGNORECASE | re.MULTILINE)
# AD-76-1: the Since values that mark a capability the code delivered before any feature
_AS_FOUND = frozenset({"birth (as found)", "as found"})


def _since_is_as_found(row):
    """Whether a SCOPE `In scope` table row marks its capability as found — the
    code already delivered it at a brownfield birth, so no issue will build it
    (harness #76). `row` is one `| CAP-N | … | Since |` line; its last cell is
    the `Since` cell, read trimmed and case-insensitively against `_AS_FOUND`.
    Pure; never raises."""
    since = row.strip().strip("|").split("|")[-1]
    return " ".join(since.split()).lower() in _AS_FOUND


def check_spec_coverage():
    """Every in-scope capability of `docs/SCOPE.md` is named on some issue's
    `Satisfies:` line, open or closed (harness D-054) — except one whose `Since`
    cell says `birth (as found)` or `as found` (harness #76). Not checked in a work
    session, loop or interactive — the gate's marker is armed, and issues are
    planning's to write, so a gap is never the session's failure — nor where
    SCOPE is absent or `gh` cannot answer."""
    if (
        os.environ.get("AUTOCODER_MODE") == "loop"
        or (ROOT / ".autocoder/state/work-in-progress").exists()
    ):
        return None
    scope = read("docs/SCOPE.md")
    if scope is None:
        return []
    section = re.search(r"^##\s+In scope\s*$(.*?)(?=^##\s|\Z)", scope, re.MULTILINE | re.DOTALL)
    rows = (section.group(1) if section else "").splitlines()
    found = set()
    for row in rows:
        m = _SCOPE_CAP_RE.match(row)
        if m and not _since_is_as_found(row):
            found.add(m.group(1))
    capabilities = sorted(found, key=lambda c: int(c[4:]))
    if not capabilities:
        return []
    bodies = all_issue_bodies()
    if bodies is None:
        return None
    satisfied = set()
    for _number, body in bodies:
        for line in _SATISFIES_RE.findall(body):
            satisfied |= {c.upper() for c in re.findall(r"CAP-\d+", line, re.IGNORECASE)}
    return [
        f"{cap} is in scope but no issue's Satisfies: names it — planning decomposes it, "
        "or an amendment moves it out of scope"
        for cap in capabilities
        if cap not in satisfied
    ]


def check_no_fan_out_table():
    text = read("docs/contracts.md") or ""
    return (
        [
            "docs/contracts.md still has a `## Fan-out` table — fan-out is computed, never written (harness D-040)"
        ]
        if _FAN_OUT_TABLE_RE.search(text)
        else []
    )


CHECKS = (
    check_touches_ids_exist,
    check_owner_sections_exist,
    check_paths_match_a_file,
    check_fitness_ids,
    check_synopsis_within_cap,
    check_claude_md_short,
    check_no_placeholders,
    check_cited_records_exist,
    check_superseded_records_marked,
    check_index_matches_records,
    check_spec_coverage,
    check_no_fan_out_table,
)


# ------------------------------------------------------------------ pytest


def _assert(found, skipped_message=None):
    if found is None:
        try:
            import pytest

            pytest.skip(skipped_message or "skipped")
        except ImportError:
            return
    assert not found, "\n".join(found)


def test_every_touches_id_exists_in_the_registry():
    _assert(check_touches_ids_exist(), "gh is absent or cannot list the issues")


def test_every_contract_owner_section_exists_in_plan():
    _assert(check_owner_sections_exist())


def test_every_contract_path_glob_matches_a_tracked_file():
    _assert(check_paths_match_a_file())


def test_fitness_ids_are_well_formed_and_not_reserved():
    _assert(check_fitness_ids())


def test_the_synopsis_is_within_its_cap():
    _assert(check_synopsis_within_cap())


def test_claude_md_is_under_sixty_lines():
    _assert(check_claude_md_short())


def test_no_placeholder_is_left_in_a_control_document():
    _assert(check_no_placeholders())


def test_every_cited_decision_record_exists():
    _assert(check_cited_records_exist())


def test_a_superseded_record_is_marked():
    _assert(check_superseded_records_marked())


def test_the_decision_index_matches_the_records():
    _assert(check_index_matches_records())


def test_every_capability_in_scope_is_satisfied():
    _assert(check_spec_coverage())


def test_fan_out_is_not_written_down():
    _assert(check_no_fan_out_table())


# ------------------------------------------------------------------ script


def main():
    failed = 0
    for check in CHECKS:
        found = check()
        name = check.__name__[len("check_") :]
        if found is None:
            print(f"skip  {name}")
            continue
        if found:
            failed += 1
            print(f"FAIL  {name}")
            for line in found:
                print(f"      {line}")
        else:
            print(f"ok    {name}")
    print(f"control-docs: {len(CHECKS) - failed}/{len(CHECKS)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
