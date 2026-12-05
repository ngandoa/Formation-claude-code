"""Statistiques de la classe."""

from etudiants import etudiants


def calculer_moyenne():
    notes = [etudiant["note"] for etudiant in etudiants]
    return sum(notes) / len(notes)
