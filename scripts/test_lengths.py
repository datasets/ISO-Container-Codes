"""Check the length field against the narrowly verified BIC size-code rule."""
import csv
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LengthTests(unittest.TestCase):
    def test_first_character_four_means_forty_feet(self):
        # BIC Table 1: length 12192 mm / 40 ft has code character 4.
        with (ROOT / 'data/iso-container-codes.csv').open(newline='') as source:
            rows = list(csv.DictReader(source))
        forty_foot = [r for r in rows if r['code'].startswith('4')]
        self.assertTrue(forty_foot, 'No applicable observations were checked')
        for row in forty_foot:
            with self.subTest(code=row['code']):
                self.assertEqual(row['length'], '40')
