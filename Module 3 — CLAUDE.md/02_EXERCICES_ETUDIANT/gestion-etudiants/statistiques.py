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
    # TODO MODULE 3 / LAB 3.6 : implémenter après analyse et plan.
    raise NotImplementedError("Implémentez classer_etudiants après validation du plan")
