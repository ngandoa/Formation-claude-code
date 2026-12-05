import unittest
from copy import deepcopy
from etudiants import ETUDIANTS
from statistiques import calculer_moyenne, classer_etudiants


class TestStatistiques(unittest.TestCase):
    def test_moyenne(self):
        self.assertEqual(calculer_moyenne(ETUDIANTS), 15)

    def test_moyenne_liste_vide(self):
        self.assertIsNone(calculer_moyenne([]))

    def test_classement_notes_decroissantes(self):
        classement = classer_etudiants(ETUDIANTS)
        self.assertEqual([e["note"] for e in classement], [18, 15, 15, 12])

    def test_classement_egalites_deterministe(self):
        entree = [
            {"id": 8, "nom": "Zoé", "note": 15},
            {"id": 2, "nom": "Alice", "note": 15},
            {"id": 1, "nom": "Alice", "note": 15},
        ]
        self.assertEqual([e["id"] for e in classer_etudiants(entree)], [1, 2, 8])

    def test_classement_liste_vide(self):
        self.assertEqual(classer_etudiants([]), [])

    def test_classement_sans_modifier_donnees(self):
        entree = deepcopy(ETUDIANTS)
        avant = deepcopy(entree)
        resultat = classer_etudiants(entree)
        self.assertEqual(entree, avant)
        self.assertIsNot(resultat, entree)


if __name__ == "__main__":
    unittest.main()
