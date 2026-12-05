"""Données et affichage des étudiants."""

etudiants = [
    {"nom": "Alice", "note": 15},
    {"nom": "Bob", "note": 12},
    {"nom": "Charlie", "note": 18},
]


def afficher_etudiants():
    for etudiant in etudiants:
        print(f"{etudiant['nom']} : {etudiant['note']}/20")
