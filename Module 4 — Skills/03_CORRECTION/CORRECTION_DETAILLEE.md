# Correction pédagogique — Module 4

**Le Skill d’audit est déjà fourni dans le laboratoire original.** Le travail étudiant consiste à comprendre, utiliser, vérifier et améliorer ce Skill, sans corriger le code métier.

## Résultats techniques attendus
- `python main.py` : affichage de 3 étudiants ; moyenne `15.00/20`.
- `python -m unittest discover -s tests -v` : **2 tests réussis**.
- `calculer_moyenne([])` : `ZeroDivisionError` car `len(notes)` vaut zéro.
- `test_liste_vide` passe précisément parce qu’il attend `ZeroDivisionError`. Ce succès vérifie le comportement actuel, **pas** sa conformité au besoin métier.

## Correction des exercices
1. **CLAUDE.md** donne des consignes générales et des conventions de projet. **SKILL.md** contient une procédure spécialisée, nommée `audit-python`, que l’utilisateur invoque volontairement avec `/audit-python` grâce à `disable-model-invocation: true`.
2. Rapport attendu : lecture du projet, rôles des fichiers, constat de la division par zéro, traitement prudent des autres risques, aucune édition du code. Les formulations précises changent selon Claude.
3. **Preuve** : `return sum(notes) / len(notes)` avec `notes=[]` entraîne une division par zéro. La présence d’un test qui attend cette exception est un constat testable, sans prouver l’acceptabilité métier.
4. On sépare **démontré** (liste vide), **hypothèse** (notes hors bornes selon contraintes métier) et **exécution réelle** (ne jamais inventer un résultat de test).
5. Exemple d’amélioration à ajouter dans `SKILL.md` : « Pour chaque anomalie, citer la ligne/condition qui la démontre et marquer *hypothèse* si elle n’est pas reproduite. Ajouter une rubrique *Tests non exécutés* et ne pas annoncer un succès sans sortie d’outil. »
6. Rapport étudiant : résumé, architecture, constats avec gravité et preuves, statut des tests, plan d’amélioration priorisé. **Ne pas créer/modifier le rapport sur disque par le Skill**, si celui-ci est configuré en lecture seule ; le récupérer manuellement après l’exécution.

## Exécution du laboratoire
```powershell
python main.py
python -m unittest discover -s tests -v
claude
```
Dans Claude Code : `/audit-python`.

## Remarque d’évaluation
N’exigez pas que le rapport de Claude soit mot pour mot identique à la correction. Évaluez les preuves, les limites et le respect de la consigne de lecture seule.
