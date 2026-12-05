# LAB FINAL — MODULE 07

## Construire un serveur MCP TeachMeMore en Python

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3.11+ ; SDK MCP ; Claude Code pour l’intégration réelle.  
**État initial :** Voir les tests et TODO du projet étudiant.  
**Objectif de fin :** Satisfaire tous les critères et conserver les preuves.

> **À qui s'adresse ce laboratoire ?** À l'étudiant ayant suivi les vidéos du module. Ce document est un énoncé autonome et non une correction. Chaque étape précise quoi ouvrir, quoi faire et comment contrôler le résultat. Les sorties de Claude Code varient selon les sessions : confronte-les systématiquement aux fichiers et aux tests.

## 0. Préparer son espace de travail

1. Ouvre le dépôt de la formation : https://github.com/ngandoa/Formation-claude-code.
2. Si tu ne l'as pas encore téléchargé, exécute `git clone https://github.com/ngandoa/Formation-claude-code.git` dans PowerShell ; sinon utilise les ressources téléchargeables du module dans Udemy.
3. Décompresse **l'archive des exercices étudiants** du module dans un dossier de travail dont tu possèdes les droits. N'utilise pas la correction pour commencer.
4. Ouvre le **dossier du projet** dans VS Code (`code .` depuis PowerShell) ; toutes les commandes suivantes sont à exécuter **à la racine du projet**, sauf indication contraire.
5. Vérifie `python --version` (ou `py --version`) et, pour les étapes qui le nécessitent, `claude --version`. La présence du programme Claude Code ne garantit pas que son authentification est terminée.
6. Commence par lire les fichiers du projet, et note les résultats initiaux *avant* toute modification. Ne recopie pas un résultat attendu si ton terminal affiche autre chose.

**Règle de lecture des supports :** **[DIAPO]** = consulter le PowerPoint pour le concept ; **[VS CODE]** = inspecter le fichier cité ; **[TERMINAL]** = exécuter la commande ; **[CLAUDE CODE]** = envoyer le prompt ; **[PREUVE]** = conserver une sortie ou une explication. Mets la vidéo en pause quand tu passes d'un support à l'autre.

## 1. Les fichiers de ton projet

| Fichier | Rôle |
|---|---|
| `catalogue.py` | Liste de quatre étudiants fictifs |
| `services.py` | Logique métier ; `classement()` à compléter |
| `server.py` | Exposer 4 Tools, 1 Resource et 1 Prompt (partiellement à écrire) |
| `requirements.txt` | Dépendances du laboratoire |
| `tests/test_services.py` | 8 tests de la logique métier |
| `ENONCE_LAB.md` | Énoncé original |

## Étape 1 — Isoler et préparer le projet

**À regarder :** [TERMINAL] dans `teachmemore-mcp`, [VS CODE] `requirements.txt`

1. Crée un environnement virtuel pour le laboratoire, active-le et installe les dépendances.
2. Ouvre les données fictives et distingue les fonctions métier du serveur MCP.
3. Ne place aucune donnée d’étudiant réelle dans le catalogue.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Résultat / preuve à conserver :** SDK installé ; sous Linux/macOS, activer `.venv/bin/activate` à la place.

## Étape 2 — Compléter les services sans dépendance au protocole

**À regarder :** [VS CODE] `services.py` et `tests/test_services.py`

1. Implémente `classement()` avec un tri **note décroissante, nom croissant**.
2. Renvoie une liste vide si le catalogue est vide.
3. Préserve les copies défensives et les validations existantes dans les autres fonctions.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** **8 tests sur 8** passent pour la logique métier, dont le classement attendu Charlie, Alice, Diane, Bob.

## Étape 3 — Exposer les quatre Tools

**À regarder :** [VS CODE] `server.py`

1. Crée ou complète un serveur MCP avec l’API utilisée dans le projet.
2. Expose 4 outils via `@mcp.tool()` : liste, fiche par identifiant, moyenne, classement.
3. Fais appeler les fonctions de `services.py`, plutôt que recopier la logique métier.

**Prompt à proposer à Claude Code :**

> Aide-moi à exposer les fonctions de services.py en quatre Tools MCP, sans modifier les fonctions métier et sans ajouter de données réelles. Explique chaque décorateur.

**Résultat / preuve à conserver :** Quatre fonctions Python exposées par le serveur avec des noms et descriptions compréhensibles.

## Étape 4 — Exposer une Resource et un Prompt

**À regarder :** [VS CODE] `server.py`

1. Ajoute la Resource `teachmemore://classe/rapport` avec `@mcp.resource()`.
2. Ajoute le Prompt `analyser_resultats` avec `@mcp.prompt()`.
3. Vérifie qu’aucun accès écriture aux données n’est exposé.

**Résultat / preuve à conserver :** Le serveur déclare **4 Tools, 1 Resource, 1 Prompt**.

## Étape 5 — Connecter le serveur à Claude Code

**À regarder :** [TERMINAL] et [CLAUDE CODE]

1. Démarre Claude Code depuis le dossier du projet.
2. Enregistre le serveur avec `claude mcp add` **en adaptant l’interpréteur Python et le chemin à ton poste**.
3. Utilise `/mcp` pour contrôler la connexion ; ne confonds pas tests métier et connectivité.
4. Demande un classement des étudiants et un rapport de classe à partir des données fictives.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
claude mcp --help
claude
```

**Résultat / preuve à conserver :** Capture de `/mcp` indiquant le serveur connecté et exemple de réponse provenant réellement du serveur.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Huit tests de services réussis.
- [ ] 4 Tools, 1 Resource et 1 Prompt exposés dans `server.py`.
- [ ] La connexion réelle MCP est constatée et documentée.
- [ ] Aucune donnée personnelle réelle et aucune écriture métier.

## 3. Livrables à conserver

1. `services.py` et `server.py` terminés.
2. Sortie de huit tests et capture `/mcp`.
3. Synthèse d’une page décrivant les Tools, Resource et Prompt.

## 4. En cas de difficulté

Si `/mcp` indique un échec, vérifie l’environnement Python, l’installation du SDK, le chemin du serveur et les erreurs stdout/stderr. Une connexion MCP réussie ne découle pas du seul résultat de `unittest`.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
