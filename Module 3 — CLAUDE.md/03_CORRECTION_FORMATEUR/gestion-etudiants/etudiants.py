"""Jeu de données de démonstration du module 3."""

ETUDIANTS = [
    {"id": 1, "nom": "Alice", "note": 15},
    {"id": 2, "nom": "Benoît", "note": 18},
    {"id": 3, "nom": "Chloé", "note": 12},
    {"id": 4, "nom": "David", "note": 15},
]


def afficher_etudiants(etudiants):
    """Affiche une liste d'étudiants sans la modifier."""
    if not etudiants:
        print("Aucun étudiant à afficher.")
        return
    for etudiant in etudiants:
        print(f"{etudiant['nom']} (id={etudiant['id']}) : {etudiant['note']}/20")
