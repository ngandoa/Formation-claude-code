"""Point d'entrée de la mini-application de gestion des étudiants."""

from etudiants import afficher_etudiants
from statistiques import calculer_moyenne

print("=== Gestion des étudiants ===")

afficher_etudiants()

print(f"Moyenne de la classe : {calculer_moyenne():.2f}/20")
