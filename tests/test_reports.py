import csv
import unittest
from report_audit import count, ROOT


class TestReports(unittest.TestCase):
    def test_counts_and_rejections(self):
        with (ROOT / "data/example/reports.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([n for _, n, _ in count(rows)], [5, 2, 5, 3])
        with self.assertRaises(ValueError):
            count(rows + rows)
        with self.assertRaises(ValueError):
            count([dict(rows[0], input_checksum="")])
