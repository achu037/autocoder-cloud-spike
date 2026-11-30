"""The `spike` package is a package and nothing more (C-02: `spike/__init__.py` never gains code).

Importing `spike.<module>` binds `<module>` on the package — the import
system's doing, not `spike/__init__.py`'s — so the package namespace is not
what this test reads. It reads the file (D-002).
"""

import ast
import pathlib
import unittest

import spike


class PackageTests(unittest.TestCase):
    def test_spike_package_defines_nothing_public(self):
        source = pathlib.Path(spike.__file__).read_text(encoding="utf-8")
        statements = [type(node).__name__ for node in ast.parse(source).body]
        self.assertEqual(statements, [], f"spike/__init__.py holds code: {statements}")


if __name__ == "__main__":
    unittest.main()
