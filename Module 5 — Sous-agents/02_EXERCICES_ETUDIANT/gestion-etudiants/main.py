from etudiants import etudiants, afficher_etudiants
from statistiques import calculer_moyenne


def main():
    print("=== Gestion des étudiants ===")
    afficher_etudiants(etudiants)
    print(f"Moyenne : {calculer_moyenne(etudiants):.2f}/20")


if __name__ == "__main__":
    main()
