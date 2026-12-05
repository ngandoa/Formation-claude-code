# Module 07 — Guide étudiant fondé sur le vrai projet MCP

**Formation TeachMeMore | 43 diapositives | 10 vidéos**

## Comment l’utiliser avec les vidéos déjà enregistrées

Ce guide complète les vidéos existantes. Chaque slide renvoie au **bon écran à consulter**, au **fichier réel** et à la manipulation à effectuer. Le PowerPoint présente les concepts ; VS Code permet d’observer le code ; le terminal PowerShell exécute les commandes ; Claude Code montre la connexion et les Tools. Les numéros ci-dessous sont des numéros de slides, **pas des minutages vidéo**.

### Les fichiers à ouvrir dans VS Code

- `catalogue.py` : données fictives Alice, Bob, Charlie et Diane.
- `services.py` : logique métier Python ; `classement()` reste à implémenter dans le ZIP étudiant.
- `server.py` : serveur MCP ; six TODO (4 Tools, 1 Resource, 1 Prompt) sont à compléter.
- `tests/test_services.py` : huit tests de logique métier.
- `CLAUDE.md` : consignes de travail du projet.
- `ENONCE_LAB.md` : missions du laboratoire.
- `requirements.txt` : dépendance `mcp>=2.0,<3`.

**Attention :** la version étudiant ne contient pas les décorateurs et fonctions du serveur MCP finalisés. Si une slide parle d’une fonction absente de `server.py`, c’est un objectif de l’exercice. La version complète figure dans la correction formateur.

## Démarrage du laboratoire (Windows PowerShell)

```powershell
cd "C:\CHEMIN\VERS\teachmemore-mcp"
py -3.11 -m venv .venv
# ou : py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Au départ, **8 tests sont découverts mais 3 échouent par erreur** (`NotImplementedError`) parce que la fonction `classement()` est incomplète. Quand la logique métier est corrigée, les **8 tests** doivent réussir. Ces tests ne garantissent pas encore le fonctionnement du protocole MCP.

---

## Vidéo 7.1 — Comprendre MCP — Slides 1 à 6

### Slide 1 — Claude Code × MCP — Module 7
**Écran à regarder : PowerPoint.**
Lire la slide et repérer le concept, avant de consulter les fichiers du projet.

### Slide 2 — Parcours du module
**Écran à regarder : PowerPoint.**
Lire la slide et repérer le concept, avant de consulter les fichiers du projet.

### Slide 3 — Le problème à résoudre
**Écran à regarder : PowerPoint.**
Observer la frontière entre raisonnement de Claude Code et capacité offerte par le serveur MCP.

### Slide 4 — MCP en une phrase
**Écran à regarder : PowerPoint.**
Retenir la définition du protocole MCP et sa différence avec une API métier.

### Slide 5 — Notre objectif pédagogique
**Écran à regarder : PowerPoint.**
Identifier le but du projet : connecter les données fictives de gestion des étudiants.

### Slide 6 — Ce que MCP ne fait pas
**Écran à regarder : PowerPoint.**
Noter que MCP ne remplace ni permissions ni contrôle de sécurité.

---

## Vidéo 7.2 — Architecture Host/Client/Server — Slides 7 à 10

### Slide 7 — Trois rôles complémentaires
**Écran à regarder : PowerPoint.**
Distinguer Host (Claude Code), Client MCP et serveur Python.

### Slide 8 — Le transport stdio
**Écran à regarder : PowerPoint.**
Suivre le chemin des messages stdin/stdout ; ne pas confondre sortie console et protocole.

### Slide 9 — HTTP pour les services distants
**Écran à regarder : PowerPoint.**
Comparer HTTP distant et stdio local ; le lab utilisera stdio.

### Slide 10 — Le cycle d’un appel
**Écran à regarder : PowerPoint.**
Reconstituer un appel : découverte, arguments, exécution, résultat.

---

## Vidéo 7.3 — Tools, Resources, Prompts — Slides 11 à 14

### Slide 11 — Tools : des actions appelables
**Écran à regarder : VS Code → server.py (correction après exercice).**
Retrouver les décorateurs `@mcp.tool()` et identifier les quatre fonctions exposées. Dans le projet étudiant, ces décorateurs ne sont pas encore écrits.

### Slide 12 — Resources : des données consultables
**Écran à regarder : VS Code → server.py (correction).**
Repérer `@mcp.resource("teachmemore://classe/rapport")` et la fonction `ressource_rapport()`. Absent de la version étudiant : à créer.

### Slide 13 — Prompts : des modèles de consignes
**Écran à regarder : VS Code → server.py (correction).**
Repérer `@mcp.prompt()` et `analyser_resultats()`. Distinguer modèle de consigne et exécution d’un outil.

### Slide 14 — Trois primitives, trois usages
**Écran à regarder : PowerPoint + server.py.**
Comparer les trois primitives et vérifier leurs signatures dans la correction.

---

## Vidéo 7.4 — Préparer Python et le SDK — Slides 15 à 18

### Slide 15 — Prérequis vérifiables
**Écran à regarder : Terminal PowerShell.**
Vérifier Python, VS Code et Claude Code avant d’exécuter le lab.

### Slide 16 — Créer un environnement isolé
**Écran à regarder : PowerShell — racine teachmemore-mcp.**
Créer un environnement isolé avec `py -3.11 -m venv .venv` ou `py -3 -m venv .venv` si adapté.

### Slide 17 — Installer le SDK officiel
**Écran à regarder : PowerShell — racine teachmemore-mcp.**
Installer `requirements.txt` dans `.venv` ; vérifier que le SDK MCP est disponible.

### Slide 18 — Contrôler les fichiers
**Écran à regarder : VS Code — Explorateur.**
Ouvrir `catalogue.py`, `services.py`, `server.py`, `tests/test_services.py` et `requirements.txt`.

---

## Vidéo 7.5 — Enregistrer dans Claude Code — Slides 19 à 22

### Slide 19 — Enregistrement CLI
**Écran à regarder : PowerShell — racine du projet.**
Calculer les chemins absolus de Python et de `server.py` puis enregistrer le serveur via `claude mcp add`.

### Slide 20 — Vérifier la configuration
**Écran à regarder : PowerShell et session Claude Code.**
Exécuter `claude mcp list` puis `/mcp` dans Claude Code. Seule la deuxième étape vérifie la connexion dans le client.

### Slide 21 — Appeler les Tools par leur rôle
**Écran à regarder : Claude Code — conversation.**
Demander explicitement l’appel d’un Tool TeachMeMore puis examiner les valeurs réellement retournées.

### Slide 22 — Désinstaller proprement
**Écran à regarder : PowerShell.**
Utiliser `claude mcp remove teachmemore-etudiants` uniquement si le nettoyage est nécessaire.

---

## Vidéo 7.6 — Sécurité — Slides 23 à 26

### Slide 23 — La règle du moindre privilège
**Écran à regarder : PowerPoint + server.py.**
Contrôler que les capacités du serveur sont en lecture seule : pas d’outil d’écriture ou de suppression.

### Slide 24 — Limiter les entrées
**Écran à regarder : VS Code → services.py.**
Lire `trouver_etudiant(identifiant)` ; noter le rejet de `0`, valeurs négatives, booléens et chaînes.

### Slide 25 — Séparer secrets et démonstrations
**Écran à regarder : VS Code → catalogue.py.**
Vérifier que les données sont fictives et qu’aucun secret ou identifiant réel n’est inclus.

### Slide 26 — Les résultats ne sont pas des ordres
**Écran à regarder : PowerPoint.**
Différencier réponse de Tool (donnée) et instruction fiable à exécuter.

---

## Vidéo 7.7 — Architecture et serveur — Slides 27 à 30

### Slide 27 — Architecture du mini-projet
**Écran à regarder : VS Code — explorateur.**
Observer le parcours `catalogue.py` → `services.py` → `server.py`.

### Slide 28 — Instancier MCPServer
**Écran à regarder : VS Code → server.py.**
Repérer `from mcp.server import MCPServer` et `mcp = MCPServer(...)` ; dans la version étudiant, le squelette existe déjà.

### Slide 29 — Exposer un premier outil
**Écran à regarder : VS Code → server.py.**
Compléter `liste_des_etudiants()` décorée de `@mcp.tool()` et reliée à `lister_etudiants()`.

### Slide 30 — Lancer le serveur local
**Écran à regarder : VS Code → server.py.**
Repérer `if __name__ == "__main__": mcp.run()` ; le processus attend des messages MCP sur stdio.

---

## Vidéo 7.8 — Exposer les fonctions métier — Slides 31 à 34

### Slide 31 — Lister les étudiants
**Écran à regarder : VS Code → catalogue.py, services.py et server.py.**
Suivre Alice, Bob, Charlie, Diane depuis le catalogue jusqu’au Tool de liste.

### Slide 32 — Consulter une fiche
**Écran à regarder : VS Code → services.py et server.py.**
Suivre `trouver_etudiant(identifiant)` puis le Tool `fiche_etudiant` ; tester le cas inexistant.

### Slide 33 — Calculer la moyenne
**Écran à regarder : VS Code → services.py et tests/test_services.py.**
Suivre `moyenne_generale()` puis `test_moyenne`. Jeu fourni : moyenne 15.0.

### Slide 34 — Produire un classement
**Écran à regarder : VS Code → services.py.**
Compléter `classement()` : notes décroissantes, noms croissants en cas d’égalité ; étudier `test_classement_et_exaequo`.

---

## Vidéo 7.9 — Tester et diagnostiquer — Slides 35 à 38

### Slide 35 — Tests métier automatisés
**Écran à regarder : PowerShell — racine du projet.**
Exécuter `python -m unittest discover -s tests -v` avec le Python de `.venv`. Version étudiant : trois erreurs attendues tant que `classement()` est incomplet.

### Slide 36 — Validation de la connexion
**Écran à regarder : PowerShell + Claude Code.**
Contrôler `claude mcp list`, puis `/mcp`, puis un appel de Tool ; relever le résultat réel.

### Slide 37 — Pannes fréquentes
**Écran à regarder : VS Code + terminal.**
Si échec, vérifier chemin absolu, Python du venv, SDK et pollution de stdout.

### Slide 38 — Différencier les niveaux de preuve
**Écran à regarder : PowerPoint.**
Distinguer les tests métier Python, la connexion MCP et l’usage réel dans Claude Code.

---

## Vidéo 7.10 — Laboratoire final — Slides 39 à 43

### Slide 39 — Défi étudiant
**Écran à regarder : VS Code → services.py + server.py.**
Faire le travail étudiant : implémenter `classement()`, les quatre Tools, la Resource et le Prompt.

### Slide 40 — Ordre d’exécution
**Écran à regarder : PowerShell + VS Code.**
Respecter l’ordre : environnement, code, tests, enregistrement MCP, appel dans Claude Code.

### Slide 41 — Résultats attendus
**Écran à regarder : PowerShell + Claude Code.**
Vérifier 8 tests réussis, statut serveur, appel de Tool et contenu de la réponse.

### Slide 42 — Livrables et bilan
**Écran à regarder : Explorateur VS Code.**
Rassembler les sources, capture de tests, capture `/mcp` et synthèse ; éviter toute donnée réelle.

### Slide 43 — Compétences acquises et suite
**Écran à regarder : PowerPoint.**
Récapituler le rôle du serveur MCP et les limites de la preuve fournie par les tests.

---

## Connecter le serveur terminé à Claude Code

Une fois les fonctions implémentées et les tests réussis, exécuter depuis la racine du projet :

```powershell
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
$server = (Resolve-Path .\server.py).Path
claude mcp add --scope local --transport stdio teachmemore-etudiants -- $python $server
claude mcp list
claude
```

Dans Claude Code, exécuter `/mcp`, puis demander :

> Utilise le Tool liste_des_etudiants du serveur TeachMeMore. Montre les quatre étudiants fictifs sans modifier les fichiers.

Pour supprimer la configuration de ce projet, quitter la session si nécessaire et lancer `claude mcp remove teachmemore-etudiants`.

**Ne lance pas `python server.py` en pensant voir un menu interactif** : ce serveur attend les messages MCP sur stdin et répond via stdout.

## Auto-évaluation finale

- [ ] Je sais distinguer Tool, Resource et Prompt.
- [ ] J’ai complété `classement()` et ses cas limites.
- [ ] J’ai ajouté 4 Tools, 1 Resource et 1 Prompt dans `server.py`.
- [ ] Les 8 tests métier Python passent.
- [ ] Le serveur est déclaré et connecté dans Claude Code (vérification `/mcp`).
- [ ] J’ai réellement appelé au moins un Tool et lu le résultat.
- [ ] Je sais expliquer pourquoi des tests métier réussis ne prouvent pas à eux seuls la connexion MCP.

**Limite de vérification :** les tests Python ont été exécutés localement ; la connexion avec une instance Claude Code authentifiée doit être réalisée sur le poste étudiant.
