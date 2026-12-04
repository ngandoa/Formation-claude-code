"""Serveur MCP 2.x, transport stdio, outils en lecture seule.

Important : ne rien écrire sur stdout hors protocole MCP.
"""
from mcp.server import MCPServer
from services import (
    lister_etudiants, trouver_etudiant, moyenne_generale,
    classement, rapport_classe,
)

mcp = MCPServer("TeachMeMore-Gestion-Etudiants")


@mcp.tool()
def liste_des_etudiants() -> list[dict]:
    """Liste tous les étudiants fictifs de la classe."""
    return lister_etudiants()


@mcp.tool()
def fiche_etudiant(identifiant: int) -> dict | None:
    """Retourne la fiche d'un étudiant fictif par identifiant positif."""
    return trouver_etudiant(identifiant)


@mcp.tool()
def moyenne_de_classe() -> float | None:
    """Calcule la moyenne des notes ou None si aucune donnée."""
    return moyenne_generale()


@mcp.tool()
def classement_des_etudiants() -> list[dict]:
    """Retourne le classement décroissant avec départage alphabétique."""
    return classement()


@mcp.resource("teachmemore://classe/rapport")
def ressource_rapport() -> str:
    """Rapport de classe consultable comme ressource MCP."""
    return rapport_classe()


@mcp.prompt()
def analyser_resultats() -> str:
    """Consigne réutilisable d'analyse des résultats de la classe."""
    return ("Utilise les outils MCP TeachMeMore en lecture seule. "
            "Présente l'effectif, la moyenne et le classement; "
            "signale les données manquantes. Ne modifie aucun fichier.")


if __name__ == "__main__":
    mcp.run()  # transport stdio par défaut dans le SDK MCP 2.x
