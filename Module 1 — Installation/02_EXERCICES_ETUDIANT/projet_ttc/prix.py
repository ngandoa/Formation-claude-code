"""Calcul d'un prix TTC. Contient un bug volontaire pour le laboratoire."""

def total_ttc(prix_ht: float, taux_tva: float) -> float:
    """Retourne un montant TTC. Le calcul est volontairement incorrect."""
    return prix_ht - prix_ht * taux_tva
