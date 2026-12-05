# Exercices étudiants — Module 4 : Skills Claude Code

> Ces exercices accompagnent **le projet original du module 4**. Il s’agit d’un audit en lecture seule : **ne corrigez pas `statistiques.py` dans ce module**. Travaillez dans une copie locale du répertoire `gestion-etudiants`.

## Préparation
1. Ouvrez `gestion-etudiants` dans VS Code.
2. Dans PowerShell, lancez `python main.py`.
3. Lancez `python -m unittest discover -s tests -v`. **Résultat de départ attendu : 2 tests réussis**, bien qu’une anomalie métier existe.
4. Lancez `claude` à la racine de `gestion-etudiants` (Claude Code doit être installé et authentifié).

## Exercice 1 — Retrouver la structure du Skill (slides 5 à 7)
Ouvrez `.claude/skills/audit-python/SKILL.md`. Identifiez le frontmatter YAML (`name`, `description`, `disable-model-invocation`) puis la section `Procédure`. Expliquez la différence avec les règles générales de `CLAUDE.md`.

**À remettre :** 5 lignes expliquant le rôle de ces deux fichiers.

## Exercice 2 — Exécuter un audit sans modification (slides 8 à 11)
Dans Claude Code, lancez `/audit-python`. Vérifiez que le rapport recense `main.py`, `etudiants.py`, `statistiques.py` et `tests/test_statistiques.py`. Si l’agent souhaite exécuter des tests, examinez la demande et autorisez uniquement ce que vous comprenez. Les résultats Claude ne sont pas strictement déterministes.

**À remettre :** rapport copié dans un document local `RAPPORT_ETUDIANT.md` **par vous-même après la séance**, pas créé par le Skill.

## Exercice 3 — Identifier le défaut réellement démontré (slides 10 à 12)
Dans `statistiques.py`, recherchez `calculer_moyenne` et `return sum(notes) / len(notes)`. Qu’arrive-t-il si `liste=[]` ? Dans `tests/test_statistiques.py`, lisez `test_liste_vide` : pourquoi ce test réussit-il malgré l’exception ?

**À remettre :** constat + preuve technique + distinction « test vert » et « besoin métier satisfait ».

## Exercice 4 — Vérifier les preuves et les limites (slides 10 à 11)
Pour chaque constat de Claude, distinguez : erreur démontrée, risque possible, test réellement exécuté. Si Claude affirme avoir exécuté les tests, recherchez la trace de cette exécution.

**À remettre :** tableau `Constat | Preuve | Gravité | Action proposée`.

## Exercice 5 — Améliorer uniquement la procédure (slides 13 à 14)
Modifiez **seulement** `.claude/skills/audit-python/SKILL.md` : demandez que les rapports séparent toujours faits prouvés et hypothèses, et mentionnent explicitement les tests non exécutés. Relancez `/audit-python` et comparez les deux réponses.

**À remettre :** avant/après des instructions et bilan de 5 lignes.

## Exercice 6 — Livrable final (slides 12 à 15)
Livrez `RAPPORT_ETUDIANT.md` (rédigé manuellement depuis la sortie de Claude) avec : résumé, architecture, anomalies, preuves, tests, améliorations proposées. Aucune modification du code Python attendue.

## Vérification finale
- [ ] Je sais retrouver le Skill dans `.claude/skills/audit-python/SKILL.md`.
- [ ] Je comprends pourquoi deux tests réussis ne signifient pas « aucun bug ».
- [ ] Je sais lancer `/audit-python` depuis le bon projet.
- [ ] Je peux prouver que le code n’a pas été modifié.
- [ ] Mon rapport distingue faits, hypothèses et tests.
