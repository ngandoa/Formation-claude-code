"""Services métier testables et sans modification des données source."""
from __future__ import annotations

from typing import Any
from donnees import ETUDIANTS


def _source(etudiants: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
    return ETUDIANTS if etudiants is None else etudiants


def moyenne(etudiants: list[dict[str, Any]] | None = None) -> float | None:
    """Retourne la moyenne des notes ou None si la classe est vide."""
    classe = _source(etudiants)
    if not classe:
        return None
    return sum(e["note"] for e in classe) / len(classe)


def rechercher_etudiant(identifiant: int, etudiants: list[dict[str, Any]] | None = None) -> dict[str, Any] | None:
    """Recherche un étudiant par identifiant, sans exposer l'objet original."""
    if type(identifiant) is not int or identifiant <= 0:
        raise ValueError("L'identifiant doit être un entier strictement positif")
    for etudiant in _source(etudiants):
        if etudiant["id"] == identifiant:
            return dict(etudiant)
    return None


def classement(etudiants: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    """Trie par note décroissante, puis nom alphabétique à égalité."""
    return [dict(e) for e in sorted(_source(etudiants), key=lambda e: (-e["note"], e["nom"].casefold()))]


def statistiques(etudiants: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Construit un récapitulatif sans réécrire les données d'entrée."""
    classe = _source(etudiants)
    return {"effectif": len(classe), "moyenne": moyenne(classe), "classement": classement(classe)}
