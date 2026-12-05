# TeachMeMore — Automated Code Auditor

## Prérequis
Python 3.11+ ; Claude Code uniquement pour le mode `--live`.

## Tests locaux sans IA
```powershell
python -m unittest discover -s tests -v
python audit_runner.py --mock fixtures/claude_valid.json --output reports/audit.json
```

## Exécution réelle (facultative, après vérification des permissions et de l’authentification)
```powershell
python audit_runner.py --live --output reports/audit_live.json
```

Ne lancez le mode live que dans un dépôt de formation contrôlé. N’ajoutez aucun secret à ce projet.
