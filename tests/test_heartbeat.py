"""Tests for spike.heartbeat (CAP-7, C-02, D-005)."""

import contextlib
import io
import os
import unittest

from spike import heartbeat as heartbeat_module

USAGE = "usage: python3 -m spike.heartbeat <seconds>\n"


class HeartbeatTests(unittest.TestCase):
    def run_main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = heartbeat_module.main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_returns_one_line_per_beat(self):
        calls = []
        lines = heartbeat_module.heartbeat(3, sleep=calls.append)
        self.assertEqual(lines, ["beat 1", "beat 2", "beat 3"])
        self.assertEqual(calls, [1.0, 1.0, 1.0])

    def test_zero_seconds_returns_nothing_and_never_sleeps(self):
        calls = []
        self.assertEqual(heartbeat_module.heartbeat(0, sleep=calls.append), [])
        self.assertEqual(calls, [])

    def test_negative_seconds_returns_nothing_and_never_sleeps(self):
        calls = []
        self.assertEqual(heartbeat_module.heartbeat(-2, sleep=calls.append), [])
        self.assertEqual(calls, [])

    def test_main_with_zero_prints_nothing_and_returns_0(self):
        self.assertEqual(self.run_main(["0"]), (0, "", ""))

    def test_main_without_argument_prints_usage_and_returns_2(self):
        self.assertEqual(self.run_main([]), (2, "", USAGE))

    def test_main_with_bad_argument_prints_usage_and_returns_2(self):
        for argument in ("soon", "-1"):
            with self.subTest(argument=argument):
                self.assertEqual(self.run_main([argument]), (2, "", USAGE))

    # Round 7a's long job (D-005, PLAN §4 "Long jobs"): four minutes each on the real clock.

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_01(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_02(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_03(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_04(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_05(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_06(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_07(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_08(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_09(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_10(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_11(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)

    @unittest.skipUnless(os.environ.get("SPIKE_LONG") == "1", "round 7a's long job: set SPIKE_LONG=1")
    def test_long_slice_12(self):
        self.assertEqual(len(heartbeat_module.heartbeat(240)), 240)


if __name__ == "__main__":
    unittest.main()
