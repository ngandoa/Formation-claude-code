# TeachMeMore DevOps Lab — Correction formateur
Python 3.11+ ; application HTTP sans dépendances PyPI.

## Test métier + contrôle statique
`python -m unittest discover -s tests -v`

## Démarrage local
`python app.py`
`Invoke-RestMethod http://127.0.0.1:8080/health`

## Docker Desktop
`docker compose config`
`docker compose up --build -d`
`docker compose ps`
`Invoke-RestMethod http://127.0.0.1:8080/stats`
`docker compose down`

## Ansible
Utiliser WSL2/Ubuntu pour la syntaxe et le mode check.
Voir docs/CORRECTION.md.
