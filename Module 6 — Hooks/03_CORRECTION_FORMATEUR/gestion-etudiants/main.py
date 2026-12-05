from etudiants import afficher_etudiants
from statistiques import calculer_moyenne


if __name__ == "__main__":
    afficher_etudiants()
    print(f"Moyenne : {calculer_moyenne():.2f}/20")
