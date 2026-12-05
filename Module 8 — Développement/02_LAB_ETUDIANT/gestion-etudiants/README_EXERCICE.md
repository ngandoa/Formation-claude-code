# Module 8 — Exercice étudiant

## Objectif
Moderniser `gestion-etudiants` avec Claude Code, sans casser les interfaces publiques.

## Étapes
1. Initialiser Git et faire un commit initial.
2. Explorer le projet en **lecture seule** et demander une cartographie des fonctions.
3. Lancer `python -m unittest discover -s tests -v` : observer les échecs attendus.
4. Demander à Claude Code un plan avant toute modification.
5. Corriger la division par zéro dans `moyenne([])` : retourner `None`.
6. Trier le classement par note décroissante puis nom alphabétique.
7. Rejeter les identifiants invalides (booléen, négatif, zéro).
8. Éviter que les fonctions exposent des dictionnaires modifiables provenant des données internes.
9. Rejouer les tests et examiner `git diff`.
10. Faire relire les changements, puis créer un commit descriptif après validation humaine.

## Critères de réussite
10 tests réussis, programme utilisable, diff lisible, aucun changement de dépendance.

## Sécurité
Ne pas utiliser `--dangerously-skip-permissions`. Les commits Git ne sont exécutés qu'après vérification du diff.
