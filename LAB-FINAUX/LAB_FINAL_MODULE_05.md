# LAB FINAL — MODULE 05

## Créer deux sous-agents pour analyser une application Python

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3 ; Claude Code ; les fichiers d’agents sont à créer par l’étudiant.  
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

| Fichier | Rôle |
|---|---|
| `statistiques.py` | `calculer_moyenne` à fiabiliser après l'audit |
| `tests/test_statistiques.py` | 4 cas, dont liste vide et note hors intervalle |
| `.claude/agents/README.md` | Instructions sur le répertoire des sous-agents |
| `.claude/agents/revue-python.md` | **À créer** : revue de code |
| `.claude/agents/tests-python.md` | **À créer** : audit des tests |
| `CLAUDE.md` | Conventions et contexte du projet |

## Étape 1 — Reproduire les anomalies

**À regarder :** [TERMINAL] dans `gestion-etudiants`, [VS CODE] `statistiques.py`

1. Exécute les tests et identifie précisément les deux cas problématiques.
2. Observe `sum(notes) / len(notes)` et l’absence de contrôle sur les notes supérieures à 20.
3. Ne corrige rien avant la délégation aux agents.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python main.py
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** Quatre tests exécutés ; les tests liste vide et note invalide ne réussissent pas au départ.

## Étape 2 — Créer un agent de revue en lecture seule

**À regarder :** [VS CODE] `.claude/agents/revue-python.md`

1. Crée un fichier Markdown avec des métadonnées `name`, `description`, `tools`, `model`.
2. Autorise uniquement `Read`, `Glob`, `Grep` pour cette mission.
3. Exige un rapport avec fichier, preuve, gravité et recommandation ; interdit toute modification.

**Résultat / preuve à conserver :** Le sous-agent peut être ciblé pour effectuer une revue sans modifier les sources.

## Étape 3 — Créer un agent d’analyse des tests

**À regarder :** [VS CODE] `.claude/agents/tests-python.md`

1. Crée un deuxième agent spécialisé dans la couverture et les scénarios manquants.
2. Maintiens les outils limités à la lecture.
3. Demande de distinguer tests présents, tests absents et hypothèses non vérifiées.

**Résultat / preuve à conserver :** Le deuxième agent a un rôle différent du premier.

## Étape 4 — Déclencher deux délégations distinctes

**À regarder :** [CLAUDE CODE]

1. Ouvre une nouvelle session Claude Code si nécessaire pour charger les fichiers d’agents du projet.
2. Demande explicitement la délégation à `revue-python`, puis à `tests-python`.
3. Vérifie l’existence de traces de délégation réelle ; ne te fie pas à une simple réponse qui prétend avoir invoqué un agent.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
claude
```

**Prompt à proposer à Claude Code :**

> Utilise explicitement le sous-agent revue-python pour examiner les fichiers Python sans rien modifier. Ensuite, utilise explicitement le sous-agent tests-python pour analyser les tests sans exécuter de commande. Présente deux rapports séparés.

**Résultat / preuve à conserver :** Deux analyses spécialisées, sans modification de fichiers.

## Étape 5 — Corriger après validation, pas avant

**À regarder :** [CLAUDE CODE] conversation principale ; [VS CODE] `statistiques.py`

1. Demande une synthèse et un plan de correction dans la session principale.
2. Après validation humaine, corrige la liste vide (`ValueError`) et les notes invalides (hors 0–20).
3. Relance les tests puis `main.py`.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
python main.py
```

**Prompt à proposer à Claude Code :**

> Propose un plan minimal pour corriger uniquement les problèmes confirmés. N’édite pas les fichiers tant que je n’ai pas validé.

**Résultat / preuve à conserver :** **4/4 tests réussis**, comportement métier expliqué, rapports des deux agents conservés.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Deux fichiers d’agents existent avec rôles différents.
- [ ] Les agents ne possèdent que des outils de lecture.
- [ ] Délégations effectives vérifiées.
- [ ] Une correction minimale permet de réussir les quatre tests.

## 3. Livrables à conserver

1. Deux fichiers `.claude/agents/*.md`.
2. Deux rapports d’audit + synthèse et plan.
3. `statistiques.py` corrigé et sortie des quatre tests.

## 4. En cas de difficulté

Selon la version de Claude Code, l’ancien assistant `/agents` peut être absent ; la création manuelle des fichiers demeure le support pédagogique du laboratoire. `/list-agents` ne doit pas être interprété comme une liste exhaustive des agents de projet.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
