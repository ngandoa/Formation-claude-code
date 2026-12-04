"""Correction de l'exercice bonus : classement par note décroissante."""

from etudiants import etudiants


def afficher_classement():
    classement = sorted(etudiants, key=lambda etudiant: etudiant["note"], reverse=True)
    for position, etudiant in enumerate(classement, start=1):
        print(f"{position}. {etudiant['nom']} : {etudiant['note']}/20")


if __name__ == "__main__":
    afficher_classement()
