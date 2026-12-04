# Lab module 9 — Mission étudiant

Objectif : rendre l'application Python vérifiable et prête à être lancée dans un conteneur local.

1. Exécuter `python -m unittest discover -s tests -v` puis noter les échecs.
2. Corriger `services.py` : cas liste vide et copies défensives.
3. Améliorer le Dockerfile : utilisateur non root, copie ciblée.
4. Sécuriser Compose : exposition locale, healthcheck et read_only.
5. Compléter le workflow GitHub Actions pour tester Python et construire l'image.
6. Compléter un playbook Ansible de vérification **sans déploiement**.
7. Exécuter les tests puis, si Docker est disponible, démarrer l'application et vérifier `/health`, `/students`, `/stats`.

Règles : ne pas désactiver les tests, pas de secrets, ne pas déployer sur une machine distante, pas de privilèges root.
