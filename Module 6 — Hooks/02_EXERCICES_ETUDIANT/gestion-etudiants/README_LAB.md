# LAB 6 — Hooks Claude Code (étudiant)

## Objectifs
Configurer un hook `PreToolUse` pour bloquer les éditions de `.env`, `.env.local`, `secrets/` et `.git/`, et un `PostToolUse` pour journaliser les éditions autorisées.

## Travail demandé
1. Créer `.claude/settings.json`.
2. Créer `.claude/hooks/proteger_fichiers.py` (stdin JSON, code 2 pour refuser).
3. Créer `.claude/hooks/journaliser_modifications.py` (JSON Lines, ne jamais écrire de contenu de fichier).
4. Tester localement via `python -m unittest discover -s tests -v`.
5. Redémarrer `claude`, vérifier `/hooks`, demander une modification de `statistiques.py`.
6. Tenter une modification de `.env` dans un **fichier factice sans secret**, constater le blocage.
7. Remettre le code, les sorties de tests et une capture du blocage.

**Attention :** ne jamais tester avec un véritable fichier de secrets. Les hooks sont une protection pédagogique locale, pas un moteur de contrôle d'accès exhaustif.
