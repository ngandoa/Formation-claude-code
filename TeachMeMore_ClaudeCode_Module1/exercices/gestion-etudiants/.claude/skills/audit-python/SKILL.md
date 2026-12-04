---
name: audit-python
description: Audite un petit projet Python et produit un diagnostic structuré sans modifier le code. À utiliser lorsque l'utilisateur demande un audit Python, une revue de qualité, une analyse de bugs ou une vérification des tests.
disable-model-invocation: true
---

# Audit Python TeachMeMore

## Mission
Réaliser un audit **en lecture seule** du projet Python courant. Ne crée, ne modifie, ne supprime aucun fichier. N'installe aucune dépendance. Ne prétends jamais avoir exécuté une commande que tu n'as pas exécutée.

## Procédure
1. Lis `CLAUDE.md`, `README.md`, `main.py`, `etudiants.py`, `statistiques.py` et les tests présents.
2. Présente l'architecture et le rôle de chaque fichier.
3. Identifie les risques fonctionnels (notamment liste vide), la gestion d'erreurs, les dépendances et les cas non testés.
4. Propose la commande de tests, indépendante du répertoire courant : `python -m unittest discover -s "<dossier_projet>/tests" -t "<dossier_projet>" -v`, où `<dossier_projet>` est le répertoire qui contient le dossier `.claude` de ce skill (soit 3 niveaux au-dessus du « Base directory for this skill »), et non le répertoire courant. **Demande confirmation avant toute exécution**, même si le mode de permission l'autorise.
5. Produis le rapport **dans ta réponse uniquement**, sans écrire sur disque.

## Format du rapport
- **Résumé :** 3 phrases maximum.
- **Architecture :** fichiers / rôles.
- **Constats :** tableau Gravité | Fichier | Problème | Preuve observable.
- **Tests :** exécutés ou non ; résultat ou raison de non-exécution.
- **Plan d'amélioration :** 3 étapes ordonnées ; ne réalise aucune correction.

## Limites
Ne présente pas une hypothèse comme une erreur démontrée. Ne considère pas un test de l'erreur actuelle comme une preuve que le comportement métier est correct.
