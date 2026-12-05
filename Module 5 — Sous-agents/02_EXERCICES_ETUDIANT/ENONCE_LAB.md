# LAB 5.6 — Deux sous-agents pour un audit Python

## Mission
Créer deux sous-agents spécialisés dans `.claude/agents/`. Déclencher explicitement une revue de code et une analyse des tests. Produire un rapport, puis corriger l'application seulement après validation d'un plan dans la conversation principale.

## Préparation
Ouvrir PowerShell dans `gestion-etudiants`.

```powershell
python main.py
python -m unittest discover -s tests -v
claude
```

Les tests initiaux comportent volontairement deux échecs (liste vide, note 25).

## Exercice A — revue-python.md
Créer `.claude/agents/revue-python.md` avec les champs `name`, `description`, `tools`, `model`. Limiter les outils à `Read, Glob, Grep`. Demander un rapport indiquant fichier, preuve, gravité et recommandation. Aucune modification.

## Exercice B — tests-python.md
Créer `.claude/agents/tests-python.md`, également en lecture seule, qui inspecte les tests et signale les cas absents sans exécuter de commande.

## Prompts d'exécution
1. « Utilise explicitement le sous-agent revue-python pour examiner les fichiers Python et rapporter les problèmes confirmés. Ne modifie rien. »
2. « Utilise explicitement le sous-agent tests-python pour analyser les tests existants et recommander des scénarios supplémentaires. Ne modifie rien. »
3. « Fais une synthèse des deux rapports et présente un plan de correction sans modification. »
4. Après validation : « Corrige les cas confirmés dans la conversation principale, exécute les tests et résume les changements. »

## Réussite attendue
- Deux agents chargés, délégation explicite visible.
- Identification du bug liste vide et du contrôle des notes.
- Pas de modification durant les audits.
- Tests finaux passant après correction.
- Rapport contenant preuve, action, validation.
