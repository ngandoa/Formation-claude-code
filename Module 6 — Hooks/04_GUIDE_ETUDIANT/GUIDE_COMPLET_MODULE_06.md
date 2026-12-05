# Module 6 — Guide de suivi étudiant (Hooks Claude Code)

> **À utiliser avec les vidéos déjà enregistrées.** Ce document n’est pas une consigne de tournage. Il indique où regarder et quel code ouvrir pendant la lecture. Les numéros sont ceux des **28 diapositives du PowerPoint synchronisé**, pas des minutages.

## Télécharger et préparer le lab

1. Décompresse `TeachMeMore_Module_06_Exercices_Etudiant.zip`.
2. Ouvre le dossier `gestion-etudiants` dans VS Code, puis un terminal **PowerShell** à sa racine.
3. Garde le PowerPoint disponible : il explique les idées ; les vrais fichiers Python et JSON se trouvent dans VS Code.
4. Le ZIP étudiant n’inclut pas les deux scripts ni `settings.json` : **c’est le travail à réaliser**. Ils sont fournis dans la correction séparée.
5. Travaille avec un `.env` **factice** seulement, jamais avec des secrets réels.

## Carte des fichiers du projet

| Élément | Rôle | Version étudiant |
|---|---|---|
| `main.py` | Lance l’application de démonstration | Présent |
| `statistiques.py` | Code métier modifiable pendant le lab | Présent |
| `CLAUDE.md` | Instructions de projet pour Claude Code | Présent |
| `tests/test_statistiques.py` | 2 tests de l’application | Présent |
| `tests/test_hooks.py` | 6 tests pour les Hooks | Présent |
| `.claude/settings.json` | Relie événements et scripts | À créer |
| `.claude/hooks/proteger_fichiers.py` | Décide avant édition (PreToolUse) | À créer |
| `.claude/hooks/journaliser_modifications.py` | Enregistre après édition (PostToolUse) | À créer |
| `.claude/hook-logs/edits.jsonl` | Journal généré après exécution | Généré pendant le lab |

## Parcours aligné sur le PowerPoint

**Convention :** POWERPOINT = regarder la slide ; VS CODE = ouvrir le fichier nommé ; TERMINAL = exécuter une commande ; CLAUDE CODE = vérifier l’intégration réelle dans une session.

### Introduction — Slides 1 à 2

#### Slide 01 — Présentation et objectifs
**Regarde : POWERPOINT.** Observe les quatre objectifs : événements, blocage, journalisation et laboratoire. Ne cherche pas encore de fichier technique.

#### Slide 02 — Plan des 6 leçons
**Regarde : POWERPOINT.** Repère la progression : comprendre, configurer, programmer, tester puis intégrer.

### 6.1 — Comprendre les Hooks — Slides 3 à 5

#### Slide 03 — Définition d’un Hook
**Regarde : POWERPOINT.** Observe le schéma action → événement → script. Un Hook exécute du code à un moment défini.

#### Slide 04 — Utilisations possibles
**Regarde : POWERPOINT.** Compare protection, contrôle de qualité et traçabilité. Le lab couvre surtout protection et traçabilité.

#### Slide 05 — Différences entre mécanismes
**Regarde : POWERPOINT + FICHIER.** Lis `CLAUDE.md` : ce sont des consignes. Un Hook, au contraire, est une vérification exécutée automatiquement.

### 6.2 — Événements, matchers et codes de sortie — Slides 6 à 13

#### Slide 06 — Événements
**Regarde : POWERPOINT.** Repère PreToolUse (avant) et PostToolUse (après). Le second ne peut pas annuler rétroactivement une édition.

#### Slide 07 — Flux PreToolUse 1/4
**Regarde : POWERPOINT.** Repère l’action demandée par l’utilisateur, sans exécuter de code.

#### Slide 08 — Flux PreToolUse 2/4
**Regarde : POWERPOINT.** L’outil Edit est préparé ; la modification n’est pas encore effectuée.

#### Slide 09 — Flux PreToolUse 3/4
**Regarde : POWERPOINT + CODE.** Dans `tests/test_hooks.py`, repère les dictionnaires avec `tool_input` et `file_path` : ce sont les événements JSON simulés.

#### Slide 10 — Flux PreToolUse 4/4
**Regarde : POWERPOINT.** Observe le choix autoriser/refuser. Le code `0` permet de continuer ; `2` refuse l’appel d’outil concerné.

#### Slide 11 — Flux PostToolUse
**Regarde : POWERPOINT.** Observe le journal ajouté après une action réussie : date, outil, chemin et statut.

#### Slide 12 — Matchers
**Regarde : POWERPOINT + CODE.** Dans le JSON de la correction, le matcher `Edit|Write` sélectionne les outils, pas les noms de fichiers.

#### Slide 13 — Codes de sortie
**Regarde : POWERPOINT + TERMINAL.** Lance les tests `test_normal_edit_allowed` et `test_env_blocked` une fois les scripts écrits. Compare les codes `0` et `2`.

### 6.3 — Configurer settings.json — Slides 14 à 16

#### Slide 14 — Emplacement de la configuration
**Regarde : POWERPOINT + EXPLORATEUR.** Dans le projet étudiant, `.claude/settings.json` est absent : il faut le créer. Dans la correction, il est présent.

#### Slide 15 — Architecture des fichiers
**Regarde : POWERPOINT + EXPLORATEUR.** Compare les deux projets : `.claude/settings.json`, `.claude/hooks/proteger_fichiers.py`, `.claude/hooks/journaliser_modifications.py`, `.claude/hook-logs/edits.jsonl`.

#### Slide 16 — Contenu de settings.json
**Regarde : POWERPOINT + VS CODE.** Ouvre `.claude/settings.json` de la correction et retrouve `PreToolUse`, `PostToolUse`, `matcher`, `hooks`, `type`, `command`, `timeout`.

### 6.4 — Créer le Hook PreToolUse — Slides 17 à 19

#### Slide 17 — Présentation du laboratoire
**Regarde : POWERPOINT + VS CODE.** Ouvre `gestion-etudiants` ; `main.py` démarre l’app, `statistiques.py` calcule la moyenne, `.claude/` accueille les Hooks.

#### Slide 18 — Algorithme de protection
**Regarde : POWERPOINT + CODE.** Dans la correction, ouvre `.claude/hooks/proteger_fichiers.py` et repère `protected(filename)` puis `main()`.

#### Slide 19 — Extrait du script PreToolUse
**Regarde : VS CODE + TERMINAL.** Dans `proteger_fichiers.py`, retrouve `PROTECTED_NAMES`, `PROTECTED_PARTS`, le parcours des segments de chemin et le `return 2`.

### 6.5 — Journaliser avec PostToolUse — Slides 20 à 22

#### Slide 20 — Logique PostToolUse
**Regarde : POWERPOINT + CODE.** Ouvre `.claude/hooks/journaliser_modifications.py` : repère la lecture de `stdin`, la construction de `record` et l’écriture du journal.

#### Slide 21 — Extrait du script PostToolUse
**Regarde : VS CODE.** Cherche les clés `timestamp_utc`, `event`, `tool`, `file`, `status`; note que le contenu du fichier modifié n’est pas journalisé.

#### Slide 22 — Tests hors Claude Code
**Regarde : TERMINAL.** Depuis la racine du projet, simule un JSON pour `statistiques.py`, puis pour `.env`, et inspecte `$LASTEXITCODE`.

### 6.6 — Lab, validation et diagnostic — Slides 23 à 28

#### Slide 23 — Étapes du lab
**Regarde : POWERPOINT + EXERCICES.** Suis `README_LAB.md` : configuration, Hook de protection, Hook de journalisation, tests et vérification dans Claude Code.

#### Slide 24 — Scénario bloqué
**Regarde : CLAUDE CODE + TERMINAL.** Utilise exclusivement un `.env` factice sans secret ; si aucun appel Edit/Write n’est tenté, appuie-toi sur la simulation JSON pour prouver le blocage.

#### Slide 25 — Scénario autorisé
**Regarde : CLAUDE CODE + VS CODE.** Demande une modification bénigne de `statistiques.py`, puis ouvre `.claude/hook-logs/edits.jsonl` pour vérifier la trace.

#### Slide 26 — Bonnes pratiques
**Regarde : POWERPOINT.** Retenir : un rôle par Hook, pas de secrets dans les logs, tests avant intégration et limites des contrôles.

#### Slide 27 — Diagnostic
**Regarde : POWERPOINT + VS CODE.** Vérifie successivement le dossier courant, la syntaxe JSON, le matcher, le lancement Python, la forme de l’événement et les codes de sortie.

#### Slide 28 — Conclusion
**Regarde : POWERPOINT.** Explique la différence entre protéger AVANT (PreToolUse) et tracer APRÈS (PostToolUse).

## Reproduire les démonstrations (PowerShell)

### 1 — Vérifier l’application existante

```powershell
python main.py
python -m unittest discover -s tests -v
```

Au départ, **6 tests sur 8 passent** ; 2 échouent car les fichiers Hook sont absents. Une fois les deux scripts et la configuration créés correctement, les **8 tests** doivent réussir.

### 2 — Vérifier la syntaxe de settings.json (après l’avoir créé)

```powershell
Get-Content .claude\settings.json -Raw | ConvertFrom-Json | Out-Null
```

### 3 — Simuler une modification permise

```powershell
$ok = '{"tool_name":"Edit","tool_input":{"file_path":"statistiques.py"}}'
$ok | python .claude/hooks/proteger_fichiers.py
$LASTEXITCODE
```

**Résultat attendu :** `0`.

### 4 — Simuler une modification interdite

```powershell
$ko = '{"tool_name":"Edit","tool_input":{"file_path":".env"}}'
$ko | python .claude/hooks/proteger_fichiers.py
$LASTEXITCODE
```

**Résultat attendu :** `2`, plus un message explicatif sur stderr.

### 5 — Simuler une journalisation

```powershell
$ok | python .claude/hooks/journaliser_modifications.py
Get-Content .claude\hook-logs\edits.jsonl -Tail 1
```

La ligne JSON doit mentionner l’événement, l’outil et le fichier, **sans contenu confidentiel**.

### 6 — Tester le projet

```powershell
python -m unittest discover -s tests -v
```

## Exercices et critères de réussite

| Exercice | Manipulation attendue | Preuve |
|---|---|---|
| 1 — Identifier les événements | Décrire PreToolUse et PostToolUse | Explication avant/après |
| 2 — Déclarer les Hooks | Créer `.claude/settings.json` et les matchers `Edit|Write` | JSON valide |
| 3 — Bloquer les chemins sensibles | Créer `proteger_fichiers.py` | `.env` → 2 ; `statistiques.py` → 0 |
| 4 — Journaliser | Créer `journaliser_modifications.py` | Nouvelle ligne JSONL sans contenu de fichier |
| 5 — Tester | Exécuter les tests `unittest` | 8 tests réussis |
| 6 — Vérifier dans Claude Code | Lancer `claude`, inspecter `/hooks`, demander une édition normale et une édition fictive protégée | Observation d’une action réellement interceptée ou test simulé documenté |

## Questions d’auto-vérification

1. Pourquoi le matcher `Edit|Write` ne suffit-il pas à protéger `.env` ?
2. Quelle est la différence entre le code de sortie `0` et `2` ?
3. Pourquoi journaliser uniquement des métadonnées ?
4. Pourquoi peut-on exécuter les tests Python sans connexion à Claude Code ?
5. Pourquoi cette démonstration ne garantit-elle pas la protection contre toutes les formes de modification ?

## Limites à connaître

Les Hooks du laboratoire ciblent seulement les appels d’outil `Edit` et `Write`. Une action via Bash, un outil tiers ou un autre mécanisme n’est pas nécessairement contrôlée. Un Hook ne remplace ni les permissions du système ni les revues de sécurité.

## Remise conseillée

Dépose le dossier du projet complété, la sortie des 8 tests et une courte explication des scénarios autorisé/refusé. La correction est fournie séparément à la fin du lab.
