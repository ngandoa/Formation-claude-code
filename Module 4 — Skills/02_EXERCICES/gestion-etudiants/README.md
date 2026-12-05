# LAB 4.6 — Créer un Skill `audit-python`

## Objectifs
- Distinguer CLAUDE.md d'un Skill.
- Comprendre `.claude/skills/audit-python/SKILL.md`.
- Déclencher `/audit-python` dans Claude Code.
- Obtenir un rapport en lecture seule avec une anomalie avérée.

## Prérequis
Python 3 et Claude Code authentifié. Aucune bibliothèque externe.

## Démarrage (PowerShell)
Ouvrez le dossier `gestion-etudiants` puis :
```powershell
python main.py
python -m unittest discover -s tests -v
claude
```
Dans Claude Code, saisir : `/audit-python` puis comparer le rapport avec les fichiers.

## Travail demandé
1. Identifier les champs YAML (`name`, `description`, `disable-model-invocation`).
2. Expliquer pourquoi le corps du Skill n'est pas destiné à être toujours chargé comme `CLAUDE.md`.
3. Exécuter `/audit-python` ; conserver une capture du rapport.
4. Autoriser explicitement l'exécution des tests si l'agent le demande.
5. Identifier le défaut de liste vide dans `statistiques.py`.
6. Proposer deux améliorations de la procédure d'audit, sans modifier le code.

## Vérification
La réponse doit distinguer faits observés, hypothèses et tests réellement exécutés.

> Le test de liste vide vérifie volontairement l'exception actuelle ; il ne valide pas une exigence métier.
