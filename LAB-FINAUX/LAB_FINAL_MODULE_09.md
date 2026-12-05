# LAB FINAL — MODULE 09

## Auditer et sécuriser un projet DevOps : Python, Docker, CI/CD et Ansible

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3.11+ ; Docker facultatif ; WSL2/Ubuntu ou Linux pour Ansible ; Claude Code facultatif.  
**État initial :** Voir les tests et TODO du projet étudiant.  
**Objectif de fin :** Satisfaire tous les critères et conserver les preuves.

> **À qui s'adresse ce laboratoire ?** À l'étudiant ayant suivi les vidéos du module. Ce document est un énoncé autonome et non une correction. Chaque étape précise quoi ouvrir, quoi faire et comment contrôler le résultat. Les sorties de Claude Code varient selon les sessions : confronte-les systématiquement aux fichiers et aux tests.

## 0. Préparer son espace de travail

1. Ouvre le dépôt de la formation : https://github.com/ngandoa/Formation-claude-code.
2. Si tu ne l'as pas encore téléchargé, exécute `git clone https://github.com/ngandoa/Formation-claude-code.git` dans PowerShell ; sinon utilise les ressources téléchargeables du module dans Udemy.
3. Décompresse **l'archive des exercices étudiants** du module dans un dossier de travail dont tu possèdes les droits. N'utilise pas la correction pour commencer.
4. Ouvre le **dossier du projet** dans VS Code (`code .` depuis PowerShell) ; toutes les commandes suivantes sont à exécuter **à la racine du projet**, sauf indication contraire.
5. Vérifie `python --version` (ou `py --version`) et, pour les étapes qui le nécessitent, `claude --version`. La présence du programme Claude Code ne garantit pas que son authentification est terminée.
6. Commence par lire les fichiers du projet, et note les résultats initiaux *avant* toute modification. Ne recopie pas un résultat attendu si ton terminal affiche autre chose.

**Règle de lecture des supports :** **[DIAPO]** = consulter le PowerPoint pour le concept ; **[VS CODE]** = inspecter le fichier cité ; **[TERMINAL]** = exécuter la commande ; **[CLAUDE CODE]** = envoyer le prompt ; **[PREUVE]** = conserver une sortie ou une explication. Mets la vidéo en pause quand tu passes d'un support à l'autre.

## 1. Les fichiers de ton projet

| Fichier | À travailler |
|---|---|
| `services.py` | Liste vide et copies défensives |
| `Dockerfile` | Utilisateur non root et copie ciblée |
| `.dockerignore` | Réduction du contexte de build |
| `compose.yaml` | Port local, healthcheck, système de fichiers en lecture seule |
| `.github/workflows/ci.yml` | Tests Python et construction de l'image |
| `ansible/verify.yml` | Vérification locale en lecture seule |
| `tests/test_lab.py` | 11 tests Python et contrôles statiques |
| `docs/EXERCICE.md` | Énoncé d'origine |

## Étape 1 — Exécuter le point de départ

**À regarder :** [TERMINAL] depuis `teachmemore-devops-lab`

1. Lance les tests et classe les problèmes : logique métier vs fichiers de configuration.
2. Exécute l’application localement dans un terminal séparé.
3. Dans une autre console PowerShell, interroge **`/health`** et note le résultat (la route `/` n’est pas obligatoirement définie).

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
python app.py
```

**Résultat / preuve à conserver :** Au départ **1/11 tests** réussit ; 9 échecs et 1 erreur signalent les exercices à résoudre.

## Étape 2 — Corriger les services Python

**À regarder :** [VS CODE] `services.py`

1. Retourne une copie des données de `liste_etudiants` (pas une référence mutable partagée).
2. Pour `statistiques([])`, retourne `{"total": 0, "moyenne": None}`.
3. Préserve les résultats normaux du catalogue fictif.

**Résultat / preuve à conserver :** Les quatre tests de la classe métier doivent réussir.

## Étape 3 — Améliorer l’image Docker

**À regarder :** [VS CODE] `Dockerfile`, `.dockerignore`

1. Évite `COPY . .` en privilégiant une copie ciblée des fichiers nécessaires.
2. Crée et utilise l’utilisateur applicatif non privilégié **`app`** ; le test statique attend `USER app`.
3. Assure-toi que les fichiers et permissions permettent de lancer l’application.

**Résultat / preuve à conserver :** Les deux contrôles statiques Docker passent ; l’application reste démarrable.

## Étape 4 — Sécuriser Docker Compose

**À regarder :** [VS CODE] `compose.yaml`

1. Publie le port uniquement sur l’hôte local (`127.0.0.1:8080:8080`).
2. Ajoute un `healthcheck` fonctionnel.
3. Configure `read_only: true` en tenant compte des éventuelles écritures de l’application.

**Résultat / preuve à conserver :** Les trois contrôles statiques de Compose passent.

## Étape 5 — Ajouter CI/CD et vérification Ansible

**À regarder :** [VS CODE] `.github/workflows/ci.yml`, `ansible/verify.yml`

1. Prévois une étape CI qui exécute exactement `python -m unittest discover -s tests -v`.
2. Ajoute une construction Docker dans le workflow sans publication distante.
3. Dans le playbook Ansible, impose `become: false` et utilise `ansible.builtin.stat` pour contrôler un fichier sans le modifier.
4. Ne lance aucun playbook sur un serveur de production.

**Résultat / preuve à conserver :** Les deux contrôles statiques CI et Ansible passent.

## Étape 6 — Contrôle global + démonstration facultative

**À regarder :** [TERMINAL] et éventuellement Docker/WSL

1. Relance les onze tests après les modifications.
2. Si Docker est installé, construis et démarre Compose, puis inspecte `/health`, `/students`, `/stats`.
3. Arrête et supprime les conteneurs du laboratoire à la fin.
4. Si Ansible est disponible dans WSL/Ubuntu, effectue uniquement une vérification sur l’inventaire d’exercice.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
docker compose up --build -d
docker compose ps
docker compose down
```

**Résultat / preuve à conserver :** **11/11 tests statiques et métier** ; le démarrage Docker et Ansible restent des vérifications **distinctes** et facultatives.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Les quatre tests Python métier passent.
- [ ] Dockerfile utilise USER app et pas COPY . . .
- [ ] Compose est configuré pour une exposition locale avec healthcheck et read_only.
- [ ] La CI exécute les tests ; Ansible vérifie sans élévation de privilèges.
- [ ] Onze tests réussissent.

## 3. Livrables à conserver

1. Fichiers de configuration corrigés et `services.py`.
2. Sortie des 11 tests.
3. Si effectués : captures des vérifications HTTP, Docker et Ansible.

## 4. En cas de difficulté

Les tests du fichier `tests/test_lab.py` inspectent notamment le **texte** des configurations. Ils ne constituent pas une preuve d’exécution réelle de Docker, GitHub Actions ou Ansible. N’utilise pas d’identifiants de production ni de privilèges root dans ce lab.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
