import unittest
from tools.generate_logs import generate
from tools.detect_auth import detect
from tools.triage import priority, distinct_ports

class ProfessionalTests(unittest.TestCase):
    def test_generator(self):
        rows = list(generate())
        self.assertEqual(len(rows), 600)
        self.assertEqual(list(detect(rows).values()), [10])
    def test_priority(self):
        self.assertEqual(priority("high", "high"), "critical")
        self.assertEqual(priority("low", "low"), "low")
    def test_ports(self):
        rows = [{"src_ip":"192.0.2.1","dst_ip":"198.51.100.1","dst_port":p} for p in [80,80,443]]
        self.assertEqual(list(distinct_ports(rows).values()), [2])
