# Sources vérifiées au 29 novembre 2026

- Claude Code MCP : https://code.claude.com/docs/en/mcp — commandes `claude mcp add`, `claude mcp list`, `/mcp`, configurations locales/projet.
- SDK MCP Python v2 : https://py.sdk.modelcontextprotocol.io/ — `from mcp.server import MCPServer`, décorateurs `@mcp.tool`, `@mcp.resource`, `@mcp.prompt`.
- Intégration Claude Code (SDK officiel) : https://py.sdk.modelcontextprotocol.io/get-started/real-host/ — `mcp.run()` et transport stdio.
- Migration v1→v2 : https://py.sdk.modelcontextprotocol.io/fr/whats-new/ — `FastMCP` remplacé par `MCPServer`.

## Vérifications réalisées
- 8 tests de la logique métier dans la correction exécutés localement.
- Version étudiant : test de classement échoue intentionnellement.
- Code `server.py` compilé syntaxiquement via `compile` sans importer MCP.
- Source des slides et du script : même structure de 43 sections.

## Limitation explicite
Le paquet officiel `mcp` n’est pas installé dans cet environnement de génération et aucune session Claude Code authentifiée n’a été exécutée. La communication protocolaire MCP et la découverte des Tools, Resources et Prompts doivent être vérifiées sur la machine du formateur après installation du SDK. La configuration et les imports suivent les docs officielles v2.
