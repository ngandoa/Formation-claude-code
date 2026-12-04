"""LAB MODULE 7 — compléter les décorateurs et fonctions MCP."""
from mcp.server import MCPServer
from services import lister_etudiants, trouver_etudiant, moyenne_generale, classement, rapport_classe

mcp = MCPServer("TeachMeMore-Gestion-Etudiants")

# TODO 1 : exposer un outil MCP nommé liste_des_etudiants.
# TODO 2 : exposer un outil MCP nommé fiche_etudiant(identifiant: int).
# TODO 3 : exposer un outil MCP nommé moyenne_de_classe.
# TODO 4 : exposer un outil MCP nommé classement_des_etudiants.
# TODO 5 : créer la ressource teachmemore://classe/rapport.
# TODO 6 : créer un prompt analyser_resultats.

if __name__ == "__main__":
    mcp.run()
