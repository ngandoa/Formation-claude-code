import unittest
from statistiques import calculer_moyenne


class TestStatistiques(unittest.TestCase):
    def test_moyenne_simple(self):
        self.assertEqual(calculer_moyenne([10, 20]), 15)

    def test_liste_vide(self):
        self.assertEqual(calculer_moyenne([]), 0)


if __name__ == "__main__":
    unittest.main()
