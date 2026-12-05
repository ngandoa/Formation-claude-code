# Exercices — Module 1 : découvrir Claude Code

## Exercice 1 — Lecture du projet (slides 10-11)
Ouvrez `app.py`, `prix.py`, `tests/test_prix.py`. Trouvez le point d'entrée, la fonction de calcul et les tests. Sans exécuter Claude Code, calculez le résultat attendu pour 100 EUR HT avec 20 % de TVA.

## Exercice 2 — Observer l'erreur (slide 11)
Dans PowerShell, exécutez `python app.py`, puis `python -m unittest discover -s tests -v`. Relevez le montant obtenu et les tests en échec.

## Exercice 3 — Demander une analyse sans modification (slide 12)
Dans le dossier du projet, lancez `claude` si l'outil est installé et authentifié. Utilisez :

> Explore le projet et explique pourquoi le calcul TTC est incorrect. N'effectue aucune modification dans un premier temps. Propose un plan de correction et les tests nécessaires. Attends ma validation avant de modifier les fichiers.

Si Claude Code n'est pas disponible, analysez manuellement les fichiers.

## Exercice 4 — Corriger avec contrôle (slides 12-13)
Examinez le plan, approuvez uniquement la correction de la formule, puis relancez les tests. Vérifiez que le résultat vaut 120.00 EUR.

## Exercice 5 — Livrables (slide 14)
Remettez `prix.py` corrigé, `tests/test_prix.py` et `RAPPORT_ETUDIANT.md` décrivant le bug, la solution et les résultats des tests.

## Critères de réussite
- Calcul TTC correct.
- Trois tests réussissent.
- Correction limitée et expliquée.
- Aucun secret dans le projet.
