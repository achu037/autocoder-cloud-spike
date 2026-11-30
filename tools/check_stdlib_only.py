#!/usr/bin/env python3
"""Fitness function F-06 — nothing outside the standard library is imported.

Walks every `.py` under `spike/` and `tests/`, parses it with `ast`, and
names each absolute import whose top-level package is neither in
`sys.stdlib_module_names` nor this project's own (`spike`, `tests`). Exit 1
with one line per offending import; exit 0 when there is none. On a Python
older than 3.10, which has no `sys.stdlib_module_names`, it cannot judge: it
prints one WARN line and exits 0. An import inside a `try` whose handler
catches `ImportError` or `ModuleNotFoundError` is optional and is not named
(D-001). Standard library only, by construction.
"""  # C-01

import ast
import pathlib
import sys

ROOTS = ("spike", "tests")
PROJECT = {"spike", "tests"}


def _catches_import_error(node: ast.Try) -> bool:
    """True when one of `node`'s handlers catches `ImportError` or
    `ModuleNotFoundError` — an import inside such a `try` is optional."""
    for handler in node.handlers:
        names = []
        if isinstance(handler.type, ast.Name):
            names = [handler.type.id]
        elif isinstance(handler.type, ast.Tuple):
            names = [e.id for e in handler.type.elts if isinstance(e, ast.Name)]
        if {"ImportError", "ModuleNotFoundError"} & set(names):
            return True
    return False


def offending_imports(root: pathlib.Path, stdlib: frozenset) -> list:
    """`(file, name)` for every absolute import under `root`'s project
    directories whose top-level package is neither stdlib nor the project's."""
    found = []
    for folder in ROOTS:
        for path in sorted((root / folder).rglob("*.py")):
            try:
                tree = ast.parse(path.read_text(encoding="utf-8"))
            except (SyntaxError, ValueError):
                continue  # a file that does not parse is compileall's finding, not ours
            guarded = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Try) and _catches_import_error(node):
                    guarded.update(id(n) for n in ast.walk(ast.Module(body=node.body, type_ignores=[])))
            for node in ast.walk(tree):
                if id(node) in guarded:
                    continue  # optional: the file degrades gracefully when it is absent (D-001)
                if isinstance(node, ast.Import):
                    names = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                    names = [node.module]
                else:
                    continue
                for name in names:
                    top = name.split(".")[0]
                    if top not in stdlib and top not in PROJECT:
                        found.append((str(path.relative_to(root)), name))
    return found


def main() -> int:
    """The CLI: exit 1 naming each offending import, 0 when clean or unjudgeable."""
    stdlib = getattr(sys, "stdlib_module_names", None)
    if stdlib is None:
        print(f"WARN check_stdlib_only: Python {sys.version.split()[0]} has no sys.stdlib_module_names; cannot judge")
        return 0
    root = pathlib.Path(__file__).resolve().parents[1]
    found = offending_imports(root, frozenset(stdlib))
    for rel, name in found:
        print(f"{rel}: imports {name}, which is not in the standard library")
    print(f"check_stdlib_only: {len(found)} offending import(s)")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
