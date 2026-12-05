"""Calculs statistiques sur le projet pédagogique."""


def calculer_moyenne(etudiants):
    """Renvoie la moyenne des notes ou None si la liste est vide."""
    if not etudiants:
        return None
    return sum(e["note"] for e in etudiants) / len(etudiants)


def classer_etudiants(etudiants):
    """Retourne les étudiants triés, sans toucher à la liste d'origine.

    Objectif : note décroissante ; en cas d'égalité, nom puis identifiant.
    Une liste vide doit retourner une liste vide.
    """
    return sorted(
        etudiants,
        key=lambda e: (-e["note"], e["nom"].casefold(), e["id"]),
    )
