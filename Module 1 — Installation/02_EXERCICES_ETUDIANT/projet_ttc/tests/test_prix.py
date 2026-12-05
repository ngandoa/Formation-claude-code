"""Tests de non-regression du calcul TTC."""
import unittest
from prix import total_ttc


class TestTotalTtc(unittest.TestCase):
    def test_tva_20_pourcent(self):
        self.assertAlmostEqual(total_ttc(100.0, 0.20), 120.0)

    def test_tva_zero(self):
        self.assertAlmostEqual(total_ttc(80.0, 0.0), 80.0)

    def test_autre_taux(self):
        self.assertAlmostEqual(total_ttc(50.0, 0.10), 55.0)


if __name__ == "__main__":
    unittest.main()
