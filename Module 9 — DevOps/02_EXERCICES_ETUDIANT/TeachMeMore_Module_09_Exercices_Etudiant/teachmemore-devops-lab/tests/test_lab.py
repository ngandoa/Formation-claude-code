"""Tests métier + contrôles pédagogiques statiques de configuration.
Ces tests n'exécutent NI Docker NI Ansible NI GitHub Actions.
"""
import unittest
from pathlib import Path
from services import ETUDIANTS, liste_etudiants, statistiques

ROOT = Path(__file__).resolve().parents[1]

def read(name):
    return (ROOT / name).read_text(encoding="utf-8")

class Metier(unittest.TestCase):
    def test_moyenne(self):
        self.assertEqual(statistiques()["moyenne"], 15)
    def test_liste_vide(self):
        self.assertEqual(statistiques([]), {"total": 0, "moyenne": None})
    def test_copie_des_donnees(self):
        first = liste_etudiants()
        first[0]["note"] = 0
        self.assertEqual(ETUDIANTS[0]["note"], 15)
    def test_total(self):
        self.assertEqual(statistiques()["total"], 3)

class ConfigurationStatique(unittest.TestCase):
    def test_docker_utilisateur_non_root(self):
        self.assertIn("USER app", read("Dockerfile"))
    def test_docker_pas_de_copie_integrale(self):
        self.assertNotIn("COPY . .", read("Dockerfile"))
    def test_compose_port_local(self):
        self.assertIn("127.0.0.1:8080:8080", read("compose.yaml"))
    def test_compose_healthcheck(self):
        self.assertIn("healthcheck:", read("compose.yaml"))
    def test_compose_lecture_seule(self):
        self.assertIn("read_only: true", read("compose.yaml"))
    def test_ci_tests_python(self):
        self.assertIn("python -m unittest discover -s tests -v", read(".github/workflows/ci.yml"))
    def test_ansible_controle_sans_privilege(self):
        data = read("ansible/verify.yml")
        self.assertIn("become: false", data)
        self.assertIn("ansible.builtin.stat", data)

if __name__ == "__main__":
    unittest.main()
