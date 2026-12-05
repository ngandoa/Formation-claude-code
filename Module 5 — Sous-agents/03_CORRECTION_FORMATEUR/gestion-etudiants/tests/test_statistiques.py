import unittest
from statistiques import calculer_moyenne


class TestMoyenne(unittest.TestCase):
    def test_trois_etudiants(self):
        self.assertEqual(calculer_moyenne([{"note": 12}, {"note": 15}, {"note": 18}]), 15)

    def test_un_etudiant(self):
        self.assertEqual(calculer_moyenne([{"note": 17}]), 17)

    def test_liste_vide(self):
        with self.assertRaises(ValueError):
            calculer_moyenne([])

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            calculer_moyenne([{"note": 25}])


if __name__ == "__main__":
    unittest.main()
