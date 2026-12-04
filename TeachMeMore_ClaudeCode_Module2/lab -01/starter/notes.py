"""LAB 01 — Application de calcul de moyenne volontairement défectueuse."""

def calculer_moyenne(notes):
    return sum(notes) / len(notes)

if __name__ == "__main__":
    print("Classe A :", calculer_moyenne([12, 15, 18]))
    print("Classe vide :", calculer_moyenne([]))
