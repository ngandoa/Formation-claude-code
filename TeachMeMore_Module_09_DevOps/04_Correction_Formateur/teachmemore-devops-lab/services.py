"""Services métier testables indépendamment de Docker."""
ETUDIANTS = [
    {"id": 1, "nom": "Alice", "note": 15},
    {"id": 2, "nom": "Bob", "note": 12},
    {"id": 3, "nom": "Charlie", "note": 18},
]

def liste_etudiants():
    """Retourne des copies pour protéger les données de référence."""
    return [dict(e) for e in ETUDIANTS]

def statistiques(etudiants=None):
    """Renvoie None quand aucune moyenne ne peut être calculée."""
    source = ETUDIANTS if etudiants is None else etudiants
    moyenne = round(sum(e["note"] for e in source) / len(source), 2) if source else None
    return {"total": len(source), "moyenne": moyenne}
