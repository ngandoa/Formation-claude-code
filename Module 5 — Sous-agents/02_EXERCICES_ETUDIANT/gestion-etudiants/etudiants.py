etudiants = [
    {"nom": "Alice", "note": 15},
    {"nom": "Bob", "note": 12},
    {"nom": "Charlie", "note": 18},
]

def afficher_etudiants(liste):
    for etudiant in liste:
        print(f"{etudiant['nom']} : {etudiant['note']}/20")
