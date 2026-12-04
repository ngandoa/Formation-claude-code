"""Version étudiant : corriger les cas limites de ce service."""
ETUDIANTS = [
    {"id": 1, "nom": "Alice", "note": 15},
    {"id": 2, "nom": "Bob", "note": 12},
    {"id": 3, "nom": "Charlie", "note": 18},
]

def liste_etudiants():
    return ETUDIANTS  # TODO: éviter de divulguer des objets mutables partagés

def statistiques(etudiants=None):
    source = ETUDIANTS if etudiants is None else etudiants
    return {"total": len(source), "moyenne": sum(e["note"] for e in source) / len(source)}
