from etudiants import etudiants


def calculer_moyenne(notes=None):
    if notes is None:
        notes = [e["note"] for e in etudiants]
    if not notes:
        return 0.0
    return sum(notes) / len(notes)
