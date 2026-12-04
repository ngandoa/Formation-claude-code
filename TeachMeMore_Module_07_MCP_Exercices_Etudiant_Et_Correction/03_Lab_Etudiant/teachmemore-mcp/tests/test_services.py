import unittest
from unittest.mock import patch
import services
from catalogue import ETUDIANTS

class TestGestionEtudiants(unittest.TestCase):
    def test_lister_copie(self):
        etudiants = services.lister_etudiants()
        self.assertEqual(len(etudiants), 4)
        etudiants[0]["nom"] = "Modifié"
        self.assertEqual(ETUDIANTS[0]["nom"], "Alice")

    def test_fiche_existante(self):
        self.assertEqual(services.trouver_etudiant(3)["nom"], "Charlie")

    def test_fiche_inexistante(self):
        self.assertIsNone(services.trouver_etudiant(999))

    def test_id_invalide(self):
        for id_ in (0, -1, True, "3"):
            with self.subTest(id_=id_):
                with self.assertRaises(ValueError): services.trouver_etudiant(id_)

    def test_moyenne(self):
        self.assertEqual(services.moyenne_generale(), 15.0)

    def test_classement_et_exaequo(self):
        self.assertEqual([x["nom"] for x in services.classement()], ["Charlie", "Alice", "Diane", "Bob"])

    def test_liste_vide(self):
        with patch.object(services, "ETUDIANTS", []):
            self.assertIsNone(services.moyenne_generale())
            self.assertEqual(services.classement(), [])

    def test_rapport(self):
        rapport = services.rapport_classe()
        self.assertIn("Moyenne générale : 15.0", rapport)
        self.assertIn("Charlie", rapport)

if __name__ == "__main__": unittest.main()
