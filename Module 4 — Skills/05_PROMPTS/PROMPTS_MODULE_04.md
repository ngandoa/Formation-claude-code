# Prompts & commandes — Module 4

1. Ouvrir le terminal dans `gestion-etudiants` puis `claude`.
2. Vérifier l'arborescence du Skill sous `.claude/skills/audit-python/SKILL.md`.
3. Dans Claude Code, lancer `/audit-python`.
4. Si demandé, autoriser explicitement `python -m unittest discover -s tests -v`.
5. Prompt de suivi :

```text
Dans ton rapport, distingue les problèmes démontrés,
les risques hypothétiques et les tests réellement exécutés.
N'apporte aucune modification au code.
```

6. Pour itérer :

```text
Évalue la précision du Skill audit-python.
Propose deux améliorations de sa procédure pour rendre
les rapports plus concrets, sans modifier aucun fichier.
```

7. Après avoir modifié `SKILL.md` manuellement, relancer `/audit-python` puis comparer.
