"""Calcul d'un prix TTC : correction du laboratoire."""

def total_ttc(prix_ht: float, taux_tva: float) -> float:
    """Calcule le prix TTC à partir du prix HT et d'un taux décimal."""
    return prix_ht + prix_ht * taux_tva
