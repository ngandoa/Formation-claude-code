# Correction formateur — LAB 5.6

## Avant la correction
`python -m unittest discover -s tests -v` : 4 tests, 2 erreurs attendues (liste vide et note hors intervalle).

## Après correction
`python -m unittest discover -s tests -v` : 4 tests réussis.

## Deux sous-agents
Voir les fichiers `gestion-etudiants/.claude/agents/revue-python.md` et `tests-python.md`. Tous deux sont limités à `Read, Glob, Grep` : ils examinent le dépôt sans utiliser les outils de modification ni lancer de commandes.

## Différence avec la conversation principale
Les audits sont délégués aux sous-agents. L'application des changements et l'exécution des tests sont réalisées dans la conversation principale, après validation du plan.

## Points à demander aux étudiants
- Pourquoi faut-il deux rapports spécialisés ?
- Quelle restriction technique empêche ici un agent de modifier le code ?
- Pourquoi un audit n'est-il pas une preuve de correction ?
- Comment distinguer tests constatés et tests seulement recommandés ?

## Limites de validation
Les fichiers et les tests Python ont été vérifiés localement. Le chargement effectif des sous-agents et leur délégation doivent être montrés et vérifiés sur une installation Claude Code réelle.
