"""Calculs statistiques de la mini-application."""

from etudiants import etudiants

def calculer_moyenne(liste=None):
    if liste is None:
        liste = etudiants
    notes = [e["note"] for e in liste]
    return sum(notes) / len(notes)
