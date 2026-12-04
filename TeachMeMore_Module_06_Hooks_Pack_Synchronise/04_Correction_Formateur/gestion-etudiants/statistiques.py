from etudiants import etudiants


def calculer_moyenne(notes=None):
    # Calcule la moyenne arithmétique d'une liste de notes.
    # Si aucune liste n'est fournie, utilise les notes de tous les étudiants.
    # Retourne 0.0 si la liste est vide (évite une division par zéro).
    if notes is None:
        notes = [e["note"] for e in etudiants]
    if not notes:
        return 0.0
    return sum(notes) / len(notes)
