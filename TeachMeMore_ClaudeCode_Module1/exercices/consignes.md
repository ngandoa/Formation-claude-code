# Exercices — Exploration d'un projet Python avec Claude Code

## 1. Examiner les fichiers sans les modifier

À lancer dans Claude Code depuis `gestion-etudiants` :

```text
Analyse l'ensemble du projet Python.

1. Présente la structure des fichiers.
2. Identifie le point d'entrée de l'application.
3. Explique le rôle de chaque module.
4. Explique comment les modules communiquent.
5. Présente le fonctionnement général du programme.

Ne modifie aucun fichier et n'exécute aucune commande.
```

**À vérifier :** `main.py` importe des fonctions de `etudiants.py` et de `statistiques.py`. `statistiques.py` importe la liste `etudiants`.

## 2. Représenter l'architecture

```text
Représente l'architecture de cette application avec un schéma Mermaid.
Montre les relations entre main.py, etudiants.py et statistiques.py.
Explique le fonctionnement étape par étape.
Ne modifie aucun fichier.
```

## 3. Suggérer des améliorations

```text
Identifie trois améliorations possibles dans l'organisation de ce projet.
Classe-les par priorité. Explique les avantages de chaque amélioration,
mais ne modifie aucun fichier.
```

## 4. Exercice bonus

Crée toi-même un fichier `classement.py` qui affiche les étudiants par note décroissante. Demande ensuite à Claude Code de réanalyser l'architecture. Une proposition de correction figure dans `../correction/classement.py`.

## Critères de réussite

- Tu peux expliquer le rôle de chaque fichier sans relire la réponse de Claude Code.
- Tu sais identifier les importations et le point d'entrée.
- Tu sais vérifier la cohérence du schéma produit.
- Tu sais utiliser Claude Code sans lui donner immédiatement la permission de modifier le projet.
