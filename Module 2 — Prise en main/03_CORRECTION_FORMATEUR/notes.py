"""LAB 01 — Correction de référence TeachMeMore."""

def calculer_moyenne(notes):
    """Renvoie la moyenne; refuse explicitement une liste vide."""
    if not notes:
        raise ValueError("La liste des notes ne peut pas être vide")
    return sum(notes) / len(notes)

if __name__ == "__main__":
    print("Classe A :", calculer_moyenne([12, 15, 18]))
    try:
        print("Classe vide :", calculer_moyenne([]))
    except ValueError as erreur:
        print("Erreur contrôlée :", erreur)
