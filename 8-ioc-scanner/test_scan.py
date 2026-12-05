import unittest
from pathlib import Path
from scan import scan

class ScannerTest(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(list(scan(Path(__file__).with_name("sample.csv"))), [("src_ip", "192.0.2.10")])

if __name__ == "__main__":
    unittest.main()
