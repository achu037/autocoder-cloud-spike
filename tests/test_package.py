"""The `spike` package is a package and nothing more (C-02: `spike/__init__.py` never gains code)."""

import unittest

import spike


class PackageTests(unittest.TestCase):
    def test_spike_package_defines_nothing_public(self):
        self.assertEqual([n for n in dir(spike) if not n.startswith("_")], [])


if __name__ == "__main__":
    unittest.main()
