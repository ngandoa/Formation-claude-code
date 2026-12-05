# Correction du LAB 4.6 — audit-python

## Résultat attendu
- Le Skill `/audit-python` est visible depuis la racine du projet.
- Il suit `.claude/skills/audit-python/SKILL.md` et produit un **rapport en réponse**, sans modifier les fichiers.
- Défaut principal identifié : `calculer_moyenne([])` lève `ZeroDivisionError` dans `statistiques.py`.
- Le test `test_liste_vide` passe parce qu'il **attend l'exception actuelle** ; cela ne veut pas dire que l'application gère correctement une classe vide.
- Aucun outil ou commande n'a le droit d'être déclaré exécuté sans vérification réelle.

## Diagnostic de référence
| Gravité | Fichier | Constat |
|---|---|---|
| Moyenne | statistiques.py | Division par zéro si `liste` est vide |
| Faible | etudiants.py | Valeurs de notes non validées |
| Faible | tests/test_statistiques.py | Test d'exception technique plutôt que règle métier |

## Commandes
```powershell
python main.py
python -m unittest discover -s tests -v
```

## Interprétation
3 étudiants => moyenne 15.00/20. Deux tests réussissent avant correction ; le lab porte sur l'**audit**, pas sur une correction du code.

## Variante ultérieure (hors module 4)
Adapter la fonction pour lever `ValueError` avec un message compréhensible et changer le test en conséquence, dans un module de développement ou d'agents.
