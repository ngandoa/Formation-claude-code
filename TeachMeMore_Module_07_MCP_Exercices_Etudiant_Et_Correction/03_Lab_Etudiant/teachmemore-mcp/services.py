"""Logique métier pure : aucun import MCP nécessaire."""
from catalogue import ETUDIANTS


def lister_etudiants() -> list[dict]:
    """Retourne une copie de la liste des étudiants."""
    return [dict(e) for e in ETUDIANTS]


def trouver_etudiant(identifiant: int) -> dict | None:
    """Recherche un étudiant par identifiant positif."""
    if not isinstance(identifiant, int) or isinstance(identifiant, bool) or identifiant <= 0:
        raise ValueError("L'identifiant doit être un entier strictement positif")
    return next((dict(e) for e in ETUDIANTS if e["id"] == identifiant), None)


def moyenne_generale() -> float | None:
    """Retourne None si la liste des étudiants est vide."""
    if not ETUDIANTS:
        return None
    return round(sum(e["note"] for e in ETUDIANTS) / len(ETUDIANTS), 2)


def classement() -> list[dict]:
    """Classe les étudiants par note décroissante, puis nom croissant."""
    raise NotImplementedError("TODO : trier par note décroissante puis nom croissant")


def rapport_classe() -> str:
    """Rapport lisible sans aucune donnée personnelle réelle."""
    moyenne = moyenne_generale()
    lines = ["RAPPORT DE CLASSE — TeachMeMore (données fictives)"]
    lines.append(f"Nombre d'étudiants : {len(ETUDIANTS)}")
    lines.append(f"Moyenne générale : {moyenne if moyenne is not None else 'non disponible'}")
    for rang, e in enumerate(classement(), 1):
        lines.append(f"{rang}. {e['nom']} — {e['note']}/20")
    return "\n".join(lines)
