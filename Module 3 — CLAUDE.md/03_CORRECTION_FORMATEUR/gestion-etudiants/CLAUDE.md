# TeachMeMore — Gestion des étudiants

## Architecture
- `main.py` : entrée de l’application et affichage du classement.
- `etudiants.py` : données et affichage, ne pas les modifier.
- `statistiques.py` : moyenne et classement.
- `tests/test_statistiques.py` : vérification.

## Conventions
- Python 3, bibliothèque standard uniquement.
- Préserver les fonctions publiques existantes et leurs signatures.
- Proposer un plan avant toute modification importante.
- Ne pas modifier le jeu de données ni les tests pour les faire réussir.
- Le classement est décroissant sur la note ; en cas d'égalité, départager par le nom (insensible à la casse), puis l'identifiant.
- Ne pas modifier la liste d'origine et gérer une liste vide sans exception.

## Contrôles
- `python -m unittest discover -s tests -v`
- `python main.py`
- Expliquer les changements et le résultat des tests.
