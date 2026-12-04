def calculer_moyenne(etudiants):
    if not etudiants:
        raise ValueError("La liste des étudiants est vide")
    notes = []
    for etudiant in etudiants:
        note = etudiant["note"]
        if not isinstance(note, (int, float)) or isinstance(note, bool) or not 0 <= note <= 20:
            raise ValueError("Chaque note doit être un nombre compris entre 0 et 20")
        notes.append(note)
    return sum(notes) / len(notes)
