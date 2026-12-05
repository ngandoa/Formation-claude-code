# Commandes PowerShell du module 8

Depuis le dossier `gestion-etudiants` :

```powershell
python --version
python main.py
python -m unittest discover -s tests -v
git status
git diff -- services.py
```

Sur un **nouveau dossier de laboratoire**, initialiser Git seulement si nécessaire :

```powershell
git init
git add .
git commit -m "chore: initialiser le projet"
git switch -c fix/services-etudiants
```

Ne lancez pas `git init` par-dessus un dépôt Git existant sans comprendre son état.
