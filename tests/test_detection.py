import csv
import unittest
from pathlib import Path
from tools.detect_auth import detect

class DetectionTests(unittest.TestCase):
    def test_dataset(self):
        with (Path(__file__).resolve().parents[1] / "datasets/authentication.csv").open() as handle:
            self.assertEqual(detect(csv.DictReader(handle)), {("2026-01-01T10:10:00+00:00", "192.0.2.99", "target"): 10})

    def test_empty(self):
        self.assertEqual(detect([]), {})

    def test_success_ignored(self):
        row = {"timestamp":"2026-01-01T10:00:00Z","src_ip":"192.0.2.1","user":"alice","action":"success"}
        self.assertEqual(detect([row]*10), {})

    def test_threshold(self):
        row = {"timestamp":"2026-01-01T10:00:00Z","src_ip":"192.0.2.1","user":"alice","action":"failure"}
        self.assertEqual(len(detect([row]*5)), 1)
        self.assertEqual(detect([row]*4), {})
