"""Données de démonstration pour TeachMeMore."""

etudiants = [
    {"nom": "Alice", "note": 15},
    {"nom": "Bob", "note": 12},
    {"nom": "Charlie", "note": 18},
]

def afficher_etudiants(liste=None):
    if liste is None:
        liste = etudiants
    for etudiant in liste:
        print(f"{etudiant['nom']} : {etudiant['note']}/20")
