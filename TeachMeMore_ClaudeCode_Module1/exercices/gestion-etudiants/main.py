from etudiants import afficher_etudiants
from statistiques import calculer_moyenne

if __name__ == "__main__":
    print("=== Gestion des étudiants ===")
    afficher_etudiants()
    print(f"Moyenne de la classe : {calculer_moyenne():.2f}/20")
