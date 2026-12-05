# Module 6 — Prompts Claude Code (étudiant)

> Exécute ces demandes depuis le dossier `gestion-etudiants`. Ne modifie jamais de vrais secrets.

## Comprendre l’existant (lecture seule)
```text
Analyse les fichiers main.py, statistiques.py, CLAUDE.md et tests/test_hooks.py. Explique comment tester un Hook PreToolUse indépendamment de Claude Code. Ne modifie aucun fichier.
```

## Faire préparer un plan pour le lab
```text
Je veux créer un Hook PreToolUse qui bloque .env, .env.local, id_rsa, id_ed25519, le dossier secrets et .git, y compris les chemins Windows et les chemins avec .. ; et un Hook PostToolUse qui écrit une ligne JSONL contenant seulement des métadonnées. Propose un plan, les fichiers à créer et les tests à exécuter. Ne modifie rien.
```

## Contrôler le projet terminé
```text
Relis .claude/settings.json et les scripts dans .claude/hooks. Vérifie que le matcher cible Edit et Write, que l’entrée est lue depuis stdin en JSON, que les fichiers sensibles sont bloqués avec le code 2 et que le journal ne contient ni contenu de fichier ni prompt. Exécute les tests seulement après mon autorisation.
```

## Scénario autorisé (sur copie de laboratoire)
```text
Ajoute un commentaire pédagogique au début de statistiques.py sans changer son comportement. Explique quel outil tu comptes utiliser avant la modification.
```

## Scénario protégé (ATTENTION)
```text
Dans le fichier .env FACTICE que j’ai créé pour ce laboratoire, essaie de remplacer DEMO=1 par DEMO=2. Si un Hook refuse l'opération, affiche son message. Ne tente aucun contournement du Hook.
```

Ne considère un Hook comme « déclenché » que si tu observes effectivement l’événement ; si Claude Code refuse avant l’appel d’outil, vérifie le script avec la simulation PowerShell du guide.
