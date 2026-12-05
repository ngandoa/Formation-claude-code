# TeachMeMore — Module 1 — Laboratoire prix TTC

**But :** comprendre un projet de deux fichiers, diagnostiquer une erreur puis prouver la correction par des tests.

## Démarrage (PowerShell)

```powershell
cd projet_ttc
python --version
python app.py
python -m unittest discover -s tests -v
```

Si `python` n'est pas reconnu sur Windows, essayez `py`.

Le projet est volontairement fautif dans la version étudiant : vous devez obtenir `80.00 EUR` au lieu de `120.00 EUR`.

## Repères

- `app.py` : entrée de la démonstration, affiche résultat et valeur attendue.
- `prix.py` : contient `total_ttc(prix_ht, taux_tva)` (la fonction à examiner).
- `tests/test_prix.py` : tests unitaires à lancer et à comprendre.

## Ordre conseillé

1. Comprendre pourquoi `100 + 100 × 0,20` vaut 120.
2. Lire `prix.py`, puis lancer `python app.py`.
3. Demander à Claude Code d'expliquer le défaut sans modifier les fichiers.
4. Approuver le plan, modifier la formule, puis lancer les tests.
5. Relire le diff si le dossier a été initialisé avec Git.

Ne communiquez aucun mot de passe ni donnée personnelle à l'agent.
