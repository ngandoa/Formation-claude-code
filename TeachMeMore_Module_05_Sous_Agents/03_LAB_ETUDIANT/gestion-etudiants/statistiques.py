def calculer_moyenne(etudiants):
    notes = [etudiant["note"] for etudiant in etudiants]
    return sum(notes) / len(notes)
