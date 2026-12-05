# Module 09 — Guide étudiant fondé sur le véritable projet DevOps

**Formation :** TeachMeMore — Claude Code  
**Cours :** Claude Code pour DevOps et infrastructure  
**Support vidéo :** six leçons ; slides 1 à 30  
**Source :** PowerPoint, script de lecture, prompts et ZIP étudiant du module 9.

> Ce document accompagne les vidéos **déjà enregistrées**. Les slides expliquent les notions ; VS Code montre leur traduction dans les fichiers ; le terminal vérifie le comportement ; Claude Code peut proposer un audit ou une modification. Les repères sont par slide, **pas par minutage vidéo**, car l’enregistrement final n’a pas été analysé.

## Préparation

1. Décompresser `TeachMeMore_Module_09_Exercices_Etudiant.zip`.
2. Ouvrir le dossier `teachmemore-devops-lab` dans VS Code.
3. Vérifier que Python 3.11+ est disponible et que le terminal est à la racine du projet.
4. Garder à portée de main `docs/EXERCICE.md` et ce guide. Docker Desktop est facultatif pour les tests statiques ; WSL/Ubuntu + Ansible sert aux vrais tests du playbook.
5. **Ne pas ouvrir la correction avant d’avoir tenté le lab** ; les fichiers étudiant sont volontairement incomplets.

### Où regarder ?

- **[SLIDE]** : suivre le raisonnement ou le schéma, sans chercher une instruction absente du PowerPoint.
- **[CODE]** : mettre la vidéo en pause et ouvrir le fichier nommé dans VS Code.
- **[TERMINAL]** : exécuter la commande dans le bon environnement, lire les résultats, puis reprendre la vidéo.
- **[CLAUDE CODE]** : copier le prompt précis fourni dans `05_PROMPTS` et inspecter la réponse réelle ; ne pas accepter automatiquement des changements.

## Arborescence exacte du ZIP étudiant

```text
teachmemore-devops-lab/
├── app.py
├── services.py
├── Dockerfile
├── .dockerignore
├── compose.yaml
├── CLAUDE.md
├── .github/workflows/ci.yml
├── ansible/inventory.ini
├── ansible/verify.yml
├── tests/test_lab.py
└── docs/EXERCICE.md
```

**Important :** dans `app.py`, les routes HTTP existantes sont `/health`, `/students` et `/stats`. Le navigateur sur `/` peut répondre `{"error": "not found"}` : ce n'est pas nécessairement une panne du service. Tester `/health`.

---
## Vidéo 9.1 — Audit Linux — Slides 1 à 5

**Parcours à suivre :** PowerPoint → VS Code / terminal → Claude Code.

| Slide | Écran à consulter | Ce qu’il faut observer ou faire |
|---:|---|---|
| **1** | **POWERPOINT** | Comprendre le cycle observer → analyser → planifier → vérifier. |
| **2** | **POWERPOINT** | Lire les exemples `ps aux`, `ss -lnt` et les distinguer de `systemctl restart` ou `chmod` ; commandes Linux/WSL, pas PowerShell natif. |
| **3** | **POWERPOINT** | Repérer les quatre axes du diagnostic : service, port, journaux et réponse HTTP. |
| **4** | **POWERPOINT** | Identifier le prompt de diagnostic sans actions destructives. |
| **5** | **VS CODE + POWERSHELL + CLAUDE CODE** | Ouvrir `app.py` (fonction `Handler.do_GET`, routes `/health`, `/students`, `/stats`) et `services.py` ; exécuter les tests pour observer les problèmes ; copier le prompt 9.1 dans Claude Code. Les commandes Linux proposées par Claude s’exécutent uniquement sous Linux/WSL. |

**Commande principale à identifier (si l’environnement le permet) :**

```text
`Get-ChildItem` puis `python -m unittest discover -s tests -v`
```

**À retenir :** Savoir différencier audit en lecture seule et action qui modifie un système.

**Prompt :** consulter la section correspondante dans `05_PROMPTS/PROMPTS_CLAUDE_CODE_ORIGINAUX.md`.

---

## Vidéo 9.2 — Dockerfile — Slides 6 à 10

**Parcours à suivre :** PowerPoint → VS Code Dockerfile → Docker (si disponible).

| Slide | Écran à consulter | Ce qu’il faut observer ou faire |
|---:|---|---|
| **6** | **POWERPOINT** | Distinguer Dockerfile, image et conteneur. |
| **7** | **POWERPOINT + VS CODE** | Comparer l’exemple de la slide au `Dockerfile` du ZIP étudiant : `FROM`, `WORKDIR`, `COPY`, `CMD` ; noter que `USER app` n’existe pas encore dans la version étudiant. |
| **8** | **VS CODE** | Dans `Dockerfile`, repérer `COPY . .` et l’absence de `USER app` ; ouvrir `.dockerignore` et vérifier ce qui est exclu. |
| **9** | **POWERPOINT** | Comprendre les trois preuves : build, démarrage puis requête HTTP sur `/health`. |
| **10** | **VS CODE + TERMINAL** | Comparer le Dockerfile de départ avec le comportement attendu dans `tests/test_lab.py` (`test_docker_utilisateur_non_root`, `test_docker_pas_de_copie_integrale`). Avec Docker : construire puis tester `/health`. |

**Commande principale à identifier (si l’environnement le permet) :**

```text
`docker build -t teachmemore-devops-lab .` puis `docker run --rm -p 127.0.0.1:8080:8080 teachmemore-devops-lab`
```

**À retenir :** Le Dockerfile initial est volontairement incomplet ; l’étudiant doit proposer une version non root et des copies ciblées.

**Prompt :** consulter la section correspondante dans `05_PROMPTS/PROMPTS_CLAUDE_CODE_ORIGINAUX.md`.

---

## Vidéo 9.3 — Docker Compose — Slides 11 à 15

**Parcours à suivre :** PowerPoint → VS Code compose.yaml → Docker Compose.

| Slide | Écran à consulter | Ce qu’il faut observer ou faire |
|---:|---|---|
| **11** | **POWERPOINT + VS CODE** | Ouvrir `compose.yaml` et repérer le service `web` et `build: .`. |
| **12** | **VS CODE** | Comparer `"8080:8080"` de la version étudiant avec `"127.0.0.1:8080:8080"` attendu pour un accès local. |
| **13** | **POWERPOINT + VS CODE** | Comprendre pourquoi un conteneur « running » peut être non sain ; vérifier qu’un `healthcheck:` est à ajouter. |
| **14** | **VS CODE** | Repérer les paramètres attendus `read_only: true` et `security_opt: [no-new-privileges:true]` ; ils ne sont pas encore présents dans la version étudiant. |
| **15** | **VS CODE + TERMINAL** | Exécuter `docker compose config`, puis `docker compose up --build -d`, `docker compose ps` ; tester `/health` et terminer par `docker compose down` (Docker requis). |

**Commande principale à identifier (si l’environnement le permet) :**

```text
`docker compose config` puis `docker compose up --build -d`
```

**À retenir :** Savoir montrer l’exposition locale, le contrôle de santé et les restrictions de privilèges dans `compose.yaml`.

**Prompt :** consulter la section correspondante dans `05_PROMPTS/PROMPTS_CLAUDE_CODE_ORIGINAUX.md`.

---

## Vidéo 9.4 — GitHub Actions CI/CD — Slides 16 à 20

**Parcours à suivre :** PowerPoint → VS Code .github/workflows/ci.yml → terminal.

| Slide | Écran à consulter | Ce qu’il faut observer ou faire |
|---:|---|---|
| **16** | **POWERPOINT** | Visualiser les étapes déclenchement → tests → build → résultat. |
| **17** | **VS CODE** | Ouvrir `.github/workflows/ci.yml`, lire `on:`, `jobs:`, `steps:`. Attention : le fichier étudiant n’exécute qu’un `echo "TODO tests"`. |
| **18** | **POWERPOINT + VS CODE** | Identifier les contrôles de sécurité : permissions, actions utilisées, absence de secrets et déclencheurs. |
| **19** | **VS CODE** | Comparer l’objectif deux jobs (`test` et `docker-build`) au fichier étudiant qui contient un job placeholder. |
| **20** | **TERMINAL + VS CODE** | Exécuter les tests Python localement puis vérifier que le workflow contient la vraie commande `python -m unittest discover -s tests -v`. Un run GitHub n’est démontré que s’il existe réellement. |

**Commande principale à identifier (si l’environnement le permet) :**

```text
`python -m unittest discover -s tests -v`
```

**À retenir :** Distinguer la vérification locale de la vraie exécution GitHub Actions, non reproduite par unittest.

**Prompt :** consulter la section correspondante dans `05_PROMPTS/PROMPTS_CLAUDE_CODE_ORIGINAUX.md`.

---

## Vidéo 9.5 — Ansible en lecture seule — Slides 21 à 25

**Parcours à suivre :** PowerPoint → VS Code ansible → WSL/Ubuntu.

| Slide | Écran à consulter | Ce qu’il faut observer ou faire |
|---:|---|---|
| **21** | **POWERPOINT + VS CODE** | Ouvrir `ansible/inventory.ini` et `ansible/verify.yml`; distinguer inventaire, hôte, tâches et playbook. |
| **22** | **POWERPOINT** | Repérer le rôle de WSL/Ubuntu : `ansible-playbook` n’est pas à lancer comme commande native PowerShell Windows. |
| **23** | **POWERPOINT** | Comprendre `--syntax-check` (syntaxe), `--check` (simulation selon modules), `--diff` (comparaison quand applicable). |
| **24** | **VS CODE** | Constater que la version étudiant contient `tasks: []` ; compléter `become: false`, `ansible.builtin.stat` et `ansible.builtin.assert`, sans déploiement. |
| **25** | **WSL / LINUX TERMINAL** | Après correction, exécuter la vérification de syntaxe et la simulation ; les chemins doivent correspondre à l’emplacement réel du projet dans WSL. |

**Commande principale à identifier (si l’environnement le permet) :**

```text
`ansible-playbook -i ansible/inventory.ini ansible/verify.yml --syntax-check` puis `ansible-playbook -i ansible/inventory.ini ansible/verify.yml --check`
```

**À retenir :** Un playbook de vérification ne doit pas nécessiter de privilèges élevés ni modifier l’hôte.

**Prompt :** consulter la section correspondante dans `05_PROMPTS/PROMPTS_CLAUDE_CODE_ORIGINAUX.md`.

---

## Vidéo 9.6 — Lab final DevOps — Slides 26 à 30

**Parcours à suivre :** PowerPoint → VS Code 5 fichiers → tests → Docker/Ansible optionnels.

| Slide | Écran à consulter | Ce qu’il faut observer ou faire |
|---:|---|---|
| **26** | **POWERPOINT + VS CODE** | Identifier les cinq livrables : `services.py`, `Dockerfile`, `compose.yaml`, `.github/workflows/ci.yml`, `ansible/verify.yml`. |
| **27** | **TERMINAL** | Lancer les 11 tests sur la version étudiant : résultats de référence 9 failures, 1 error, 1 passed (sur l’archive contrôlée). |
| **28** | **VS CODE** | Corriger dans cet ordre : services Python, Dockerfile, Compose, CI, Ansible. Ne pas modifier les tests pour masquer les défauts. |
| **29** | **POWERPOINT** | Séparer les preuves : tests Python et assertions statiques ; Docker runtime ; validation Ansible et/ou exécution CI réelle. |
| **30** | **TERMINAL + VS CODE** | Relancer `python -m unittest discover -s tests -v` : la correction réussit 11/11. Avec Docker, vérifier `/health`, `/students`, `/stats` ; avec WSL, vérifier le playbook. Documenter les limites des validations. |

**Commande principale à identifier (si l’environnement le permet) :**

```text
`python -m unittest discover -s tests -v`
```

**À retenir :** Remettre un projet testé, un rapport d’audit et des preuves, sans prétendre avoir exécuté Docker/CI/Ansible si ce n’est pas fait.

**Prompt :** consulter la section correspondante dans `05_PROMPTS/PROMPTS_CLAUDE_CODE_ORIGINAUX.md`.

---
## Laboratoire pratique : consignes et preuves

**Mission source :** `docs/EXERCICE.md` dans le ZIP étudiant. Travailler sur sa propre copie du projet.

| Livrable | Fichier de départ | Ce qui manque volontairement | Preuve recherchée |
|---|---|---|---|
| Comportement métier | `services.py` | Gestion de `[]` et protection des données originales | Tests `test_liste_vide`, `test_copie_des_donnees` |
| Image Docker | `Dockerfile` | `USER app` et `COPY` ciblé | Tests statiques et build Docker, si disponible |
| Orchestration locale | `compose.yaml` | Port `127.0.0.1`, healthcheck et lecture seule | Tests statiques et `docker compose config` |
| CI | `.github/workflows/ci.yml` | Remplacer le `echo "TODO tests"` par les véritables étapes tests et build | Vérifier le YAML ; GitHub Actions uniquement si une exécution réelle est disponible |
| Ansible | `ansible/verify.yml` | `become: false`, `stat` et `assert` | Tests statiques ; `--syntax-check` et `--check` sous WSL si disponible |

### Tester la version étudiant

```powershell
python -m unittest discover -s tests -v
```

**Contrôle effectué sur le ZIP original :** 11 tests exécutés, **9 failures, 1 error et 1 réussite**. Ces échecs sont attendus avant réalisation des exercices. Le test moyen peut aussi échouer après `test_copie_des_donnees` parce que `liste_etudiants()` retourne la liste partagée qui est modifiée par ce test : il s’agit d’un effet de bord à corriger, pas d’un problème du framework de test.

### Exécution locale après correction (Docker Desktop installé)

```powershell
docker compose config
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://127.0.0.1:8080/health
Invoke-RestMethod http://127.0.0.1:8080/students
Invoke-RestMethod http://127.0.0.1:8080/stats
docker compose down
```

Dans ce lab, `GET /` n’est pas une route applicative : utiliser `/health` pour valider la disponibilité.

### Contrôle Ansible sous Ubuntu / WSL (Ansible préalablement installé)

```bash
ansible-playbook -i ansible/inventory.ini ansible/verify.yml --syntax-check
ansible-playbook -i ansible/inventory.ini ansible/verify.yml --check
```

### Corrigé et prudence sur les résultats

La correction formateur réussit **11 tests Python sur 11**. Ces tests mélangent des tests métier et des assertions **statiques** sur le Dockerfile, Compose, CI et Ansible. Ils ne constituent pas une preuve d’exécution réelle de Docker, d’Ansible ou de GitHub Actions. Les vérifier séparément si l’environnement le permet.

## Auto-évaluation

- Sais-tu expliquer pourquoi l’image Docker et le conteneur ne sont pas la même chose ?
- Peux-tu retrouver dans les fichiers étudiant les `TODO` du Dockerfile, de Compose, de CI et d’Ansible ?
- Pourquoi un test réussi sur le texte de `compose.yaml` ne garantit-il pas qu’un conteneur démarre ?
- Pourquoi l’accès à `http://127.0.0.1:8080/` n’est-il pas le bon contrôle pour notre service ?
- Sais-tu distinguer `--syntax-check` et `--check` dans Ansible ?

**Livraison de l’étudiant :** fichiers corrigés, sortie des tests et court rapport expliquant les modifications et les vérifications réellement effectuées.
