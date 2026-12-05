etudiants = [
    {"nom": "Alice", "note": 15},
    {"nom": "Bob", "note": 12},
    {"nom": "Charlie", "note": 18},
]


def afficher_etudiants():
    for e in etudiants:
        print(f"{e['nom']} : {e['note']}/20")
