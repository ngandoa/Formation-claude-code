# Module 07 — Prompts à utiliser dans Claude Code

## Observer avant de modifier
```text
Analyse le projet Python ouvert, en lecture seule. Décris précisément le rôle de catalogue.py, services.py et server.py. Ne modifie aucun fichier.
```

## Planifier le laboratoire
```text
Lis ENONCE_LAB.md et les tests existants. Propose un plan en étapes pour terminer classement() et exposer quatre Tools MCP, une Resource et un Prompt. Ne modifie aucun fichier avant validation du plan.
```

## Implémenter la logique métier
```text
Dans services.py, implémente uniquement classement(). Trie les étudiants par note décroissante, et en cas d’égalité par nom alphabétique. Retourne des copies, gère une liste vide, puis lance les tests unitaires. Explique les changements.
```

## Compléter le serveur MCP
```text
Dans server.py, à partir des fonctions existantes de services.py, implémente les TODO : quatre Tools nommés liste_des_etudiants, fiche_etudiant, moyenne_de_classe et classement_des_etudiants, une Resource teachmemore://classe/rapport, un Prompt analyser_resultats. Garde des opérations en lecture seule et n’ajoute aucune donnée réelle.
```

## Après connexion
```text
Utilise le Tool liste_des_etudiants de notre serveur MCP TeachMeMore, puis appelle moyenne_de_classe et classement_des_etudiants. Cite les valeurs retournées et n’apporte aucune modification au projet.
```

## Diagnostic si le serveur reste déconnecté
```text
Aide-moi à diagnostiquer la connexion MCP locale sous Windows. Vérifie le Python de .venv, le chemin absolu de server.py, la version du SDK MCP et la configuration enregistrée. Propose d’abord des commandes de lecture et de diagnostic, sans modifier la configuration.
```

Note : les noms et décorateurs sont issus de la correction originale. La réponse de Claude Code peut varier ; contrôler les fichiers modifiés et les tests.
