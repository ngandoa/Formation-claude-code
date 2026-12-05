# TeachMeMore DevOps Lab — Version étudiant
Python 3.11+ ; application de démonstration sans dépendance externe.

## Windows PowerShell
`python -m unittest discover -s tests -v`
`python app.py`
Dans un autre terminal : `Invoke-RestMethod http://127.0.0.1:8080/health`

## Docker Desktop (facultatif tant que l'environnement n'est pas prêt)
`docker compose up --build -d`
`docker compose ps`
`docker compose down`

## Ansible
Ansible n'est pas exécuté nativement par PowerShell Windows : prévoir WSL2/Ubuntu ou Linux.
Consulter docs/EXERCICE.md.
