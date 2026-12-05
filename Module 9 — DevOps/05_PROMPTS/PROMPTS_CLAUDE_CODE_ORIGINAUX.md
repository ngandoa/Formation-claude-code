# Prompts Claude Code à copier — Module 9

## 9.1 — Audit Linux
Analyse ce projet sans modifier aucun fichier. Prépare une procédure de diagnostic Linux en lecture seule pour une application Python écoutant sur le port 8080. Explique chaque commande, son but et le résultat attendu. N’utilise ni sudo, ni restart, ni suppression.

## 9.2 — Dockerfile
Audite ce Dockerfile comme un ingénieur DevOps. Explique FROM, WORKDIR, COPY, USER et CMD, puis propose une version plus sûre sans l’appliquer. Ne modifie aucun fichier avant mon accord.

## 9.3 — Compose
Lis compose.yaml. Explique la publication du port, read_only, security_opt et healthcheck. Identifie les changements nécessaires pour une démonstration locale. Propose un plan, sans modification immédiate.

## 9.4 — CI/CD
Analyse ce workflow GitHub Actions. Il ne teste pas le projet. Propose deux jobs : tests Python et build Docker, avec permissions minimales. Explique chaque changement avant toute écriture. Ne déploie rien.

## 9.5 — Ansible
Analyse ce playbook sans l’exécuter. Explique inventory, hosts, become, stat, assert et debug. Confirme ce qui pourrait modifier l’hôte. Ne fais aucune intervention distante.

## 9.6 — Lab final
Lis tous les fichiers du projet, classe les défauts par risque, puis propose un plan en cinq étapes : services.py, Dockerfile, Compose, GitHub Actions et Ansible. Ne modifie rien avant mon accord. Après chaque étape autorisée, indique les vérifications réalisées et les résultats effectivement observés.
