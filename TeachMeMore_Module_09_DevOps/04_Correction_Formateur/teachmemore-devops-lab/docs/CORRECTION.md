# Correction et vérification — Module 9

- services.py : gère la liste vide et renvoie des copies de dictionnaires.
- Dockerfile : utilisateur `app` non root, copie sélective.
- compose.yaml : port lié à 127.0.0.1, healthcheck, filesystem read_only, no-new-privileges.
- Workflow CI : tests Python, compilation et build Docker.
- Ansible : vérification locale, aucune mutation système.

## Vérification hors Docker et Ansible
`python -m unittest discover -s tests -v`
Les 11 contrôles sont des tests métier et des assertions **statiques** sur le texte des configurations ; ce n'est pas une validation complète du runtime Docker / Ansible / GitHub Actions.

## Vérification Docker à effectuer sur le poste du formateur
`docker compose config`
`docker compose up --build -d`
`docker compose ps`
`Invoke-RestMethod http://127.0.0.1:8080/health`
`Invoke-RestMethod http://127.0.0.1:8080/stats`
`docker compose down`

## Vérification Ansible (WSL Ubuntu avec Ansible installé)
`cd /mnt/c/.../teachmemore-devops-lab`
`ansible-playbook -i ansible/inventory.ini ansible/verify.yml --syntax-check`
`ansible-playbook -i ansible/inventory.ini ansible/verify.yml --check`
