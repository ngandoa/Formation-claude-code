# Correction — Module 6

Configuration : `.claude/settings.json`
Scripts : `.claude/hooks/proteger_fichiers.py`, `journaliser_modifications.py`

## Tests
Depuis la racine : `python -m unittest discover -s tests -v`

## Vérification sans Claude
- `Get-Content .claude\settings.json | ConvertFrom-Json`
- Les tests `TestHooks` simulent l'entrée JSON sur stdin et contrôlent les codes 0/2.
- L'événement `PostToolUse` enregistre un JSONL sans contenu de fichier.

## Vérification dans Claude Code
Démarrer `claude` depuis ce dossier, exécuter `/hooks`, puis demander une modification de fichier normal et de `.env` factice.

## Limites
Matcher `Edit|Write` uniquement : pas de protection complète des changements via Bash, scripts tiers ou outils MCP. Le hook ne remplace pas la gestion des permissions, ni la sécurité OS.
