# Travail étudiant — lab MCP

1. Créer un venv Python 3.11+ et installer `requirements.txt`.
2. Dans `services.py`, implémenter le classement (note descendante, nom ascendant en cas d'égalité).
3. Dans `server.py`, exposer 4 outils via `@mcp.tool()` : liste, fiche, moyenne et classement.
4. Exposer une ressource `teachmemore://classe/rapport` avec `@mcp.resource()`.
5. Exposer un prompt `analyser_resultats` avec `@mcp.prompt()`.
6. Lancer les 8 tests, corriger les éventuels échecs.
7. Enregistrer le serveur avec `claude mcp add`, puis confirmer sa connexion avec `/mcp`.
8. Demander à Claude Code de consulter les données fictives uniquement en lecture seule.

**Livrables :** fichiers sources, capture du résultat des tests, capture de `/mcp`, synthèse d'une page. N'utilise aucune donnée personnelle réelle.
