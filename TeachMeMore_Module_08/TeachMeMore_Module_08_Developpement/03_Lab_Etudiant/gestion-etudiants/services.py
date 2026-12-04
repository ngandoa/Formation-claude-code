"""Services étudiants — version de départ volontairement imparfaite."""
from donnees import ETUDIANTS


def moyenne(etudiants=None):
    if etudiants is None:
        etudiants = ETUDIANTS
    if not etudiants:
        return None
    return sum(e["note"] for e in etudiants) / len(etudiants)


def rechercher_etudiant(identifiant, etudiants=None):
    if etudiants is None:
        etudiants = ETUDIANTS
    for etudiant in etudiants:
        if etudiant["id"] == identifiant:
            return etudiant
    return None


def classement(etudiants=None):
    if etudiants is None:
        etudiants = ETUDIANTS
    return sorted(etudiants, key=lambda e: e["note"])


def statistiques(etudiants=None):
    if etudiants is None:
        etudiants = ETUDIANTS
    return {"effectif": len(etudiants), "moyenne": moyenne(etudiants), "classement": classement(etudiants)}
