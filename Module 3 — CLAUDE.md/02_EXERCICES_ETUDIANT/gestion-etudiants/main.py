"""Point d'entrée du fil rouge gestion-etudiants."""
from etudiants import ETUDIANTS, afficher_etudiants
from statistiques import calculer_moyenne, classer_etudiants


def main():
    print("=== Étudiants ===")
    afficher_etudiants(ETUDIANTS)
    print(f"Moyenne : {calculer_moyenne(ETUDIANTS):.2f}/20")
    print("\n=== Classement ===")
    # Cette étape échoue volontairement dans le ZIP étudiant.
    afficher_etudiants(classer_etudiants(ETUDIANTS))


if __name__ == "__main__":
    main()
