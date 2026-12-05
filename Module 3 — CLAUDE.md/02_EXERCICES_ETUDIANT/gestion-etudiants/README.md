# LAB 3.6 — Gestion des étudiants (version étudiant)

Cette ressource complémentaire accompagne les slides 14–18 du module 3. La fonction de classement est volontairement non implémentée. **Il est normal que quatre tests échouent au départ.**

## Démarrage Windows PowerShell

```powershell
cd gestion-etudiants
python --version
python main.py
python -m unittest discover -s tests -v
```

Dans le dossier du projet, lance ensuite `claude` si Claude Code est installé et authentifié.

## Travail demandé
1. Observe la structure `main.py`, `etudiants.py`, `statistiques.py`, `tests/test_statistiques.py`.
2. À la racine, crée `CLAUDE.md` (il n'est pas fourni exprès).
3. Dans Claude Code, utilise `/init` si disponible puis **relis et complète** `CLAUDE.md` selon la slide 8.
4. Demande à Claude Code d'indiquer les règles du projet. Vérifie `/context` et confirme la prise en compte de tes consignes sans supposer qu'elles sont chargées.
5. Demande **un plan sans modification** du classement.
6. Implémente `classer_etudiants` sans modifier les données ni les signatures.
7. Passe les tests, corrige les erreurs, et lance `python main.py`.
8. Rédige une courte synthèse dans `RAPPORT_ETUDIANT.md`.

## Résultat attendu
`Benoît 18`, puis `Alice 15`, `David 15`, `Chloé 12`. En cas de doublons note + nom, trier par identifiant.

## Attention
`CLAUDE.md` est un fichier d'instructions, pas une barrière de sécurité. Les autorisations et tests restent indispensables.
