import unittest
from notes import calculer_moyenne

class TestCalculerMoyenne(unittest.TestCase):
    def test_moyenne_normale(self):
        self.assertEqual(calculer_moyenne([12, 15, 18]), 15)

    def test_une_note(self):
        self.assertEqual(calculer_moyenne([14]), 14)

    def test_liste_vide(self):
        with self.assertRaisesRegex(ValueError, "liste des notes"):
            calculer_moyenne([])

if __name__ == "__main__":
    unittest.main()
