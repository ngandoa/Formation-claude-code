import unittest
from services import moyenne, classement, rechercher_etudiant, statistiques


class TestServices(unittest.TestCase):
    def setUp(self):
        self.classe = [
            {"id": 1, "nom": "Alice", "note": 15},
            {"id": 2, "nom": "Bob", "note": 12},
            {"id": 3, "nom": "Charlie", "note": 18},
            {"id": 4, "nom": "Diane", "note": 15},
        ]

    def test_moyenne_normale(self):
        self.assertEqual(moyenne(self.classe), 15)

    def test_moyenne_liste_vide(self):
        self.assertIsNone(moyenne([]))

    def test_classement_descendant_et_egalite(self):
        self.assertEqual([x["nom"] for x in classement(self.classe)], ["Charlie", "Alice", "Diane", "Bob"])

    def test_classement_vide(self):
        self.assertEqual(classement([]), [])

    def test_recherche_existant(self):
        self.assertEqual(rechercher_etudiant(2, self.classe)["nom"], "Bob")

    def test_recherche_absent(self):
        self.assertIsNone(rechercher_etudiant(999, self.classe))

    def test_identifiant_invalide(self):
        with self.assertRaises(ValueError):
            rechercher_etudiant(-1, self.classe)
        with self.assertRaises(ValueError):
            rechercher_etudiant(True, self.classe)

    def test_recherche_retour_copie(self):
        fiche = rechercher_etudiant(1, self.classe)
        fiche["note"] = 0
        self.assertEqual(self.classe[0]["note"], 15)

    def test_classement_retour_copies(self):
        resultat = classement(self.classe)
        resultat[0]["note"] = 0
        self.assertEqual(self.classe[2]["note"], 18)

    def test_statistiques_liste_vide(self):
        self.assertEqual(statistiques([]), {"effectif": 0, "moyenne": None, "classement": []})


if __name__ == "__main__":
    unittest.main()
