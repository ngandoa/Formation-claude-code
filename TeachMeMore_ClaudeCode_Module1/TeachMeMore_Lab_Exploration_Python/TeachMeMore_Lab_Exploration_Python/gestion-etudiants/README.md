# Gestion des étudiants — TeachMeMore

Mini-application Python pédagogique pour le **module 2, leçon 2.4 — Explorer un projet existant avec Claude Code**.

## Prérequis

- Python 3.9 ou version supérieure
- Claude Code installé et connecté, pour les exercices d'exploration
- Aucun package externe requis

## Exécution

Dans PowerShell, place-toi dans le dossier `gestion-etudiants`, puis lance :

```powershell
python main.py
```

Résultat attendu :

```text
=== Gestion des étudiants ===
Alice : 15/20
Bob : 12/20
Charlie : 18/20
Moyenne de la classe : 15.00/20
```

## Fichiers

- `main.py` : point d'entrée, appelle les deux modules
- `etudiants.py` : données et affichage des étudiants
- `statistiques.py` : calcule la moyenne des notes en important les données

## Exploration avec Claude Code

Ouvre un terminal dans ce dossier et lance `claude`. Consulte `../exercices/consignes.md` pour les prompts. Ne demande pas de modifications avant d'avoir terminé l'analyse du projet.

> Limite volontaire du code de départ : `calculer_moyenne()` suppose une liste non vide. Le but principal de cette leçon est d'explorer l'architecture, pas de corriger ce cas particulier.
