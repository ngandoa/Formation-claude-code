import unittest
from statistiques import calculer_moyenne

class StatistiquesTests(unittest.TestCase):
    def test_moyenne_normale(self):
        self.assertEqual(calculer_moyenne([{"nom":"A", "note":12}, {"nom":"B", "note":18}]), 15)

    def test_liste_vide(self):
        # Ce test documente un défaut connu : ZeroDivisionError.
        # L'objectif du skill est d'identifier le problème, pas de le corriger.
        with self.assertRaises(ZeroDivisionError):
            calculer_moyenne([])

if __name__ == "__main__":
    unittest.main()
