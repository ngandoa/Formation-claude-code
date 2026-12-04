# Correction formateur — lab MCP

- Le classement trie les notes par ordre décroissant; à égalité, noms alphabétiques.
- Les quatre Tools MCP sont déclarés par `@mcp.tool()`.
- Une Resource expose `teachmemore://classe/rapport`.
- Un Prompt expose `analyser_resultats`.
- Les 8 tests métier doivent réussir. Ces tests ne constituent pas une preuve de connexion réseau/protocole à Claude Code.
- Test d'intégration réel à faire dans Claude Code : `/mcp`, appel d'outils, consultation ressource et prompt si l'interface cliente les expose.
- Point de vigilance : ne pas utiliser les imports v1 `from mcp.server.fastmcp import FastMCP` avec le SDK 2.x.
