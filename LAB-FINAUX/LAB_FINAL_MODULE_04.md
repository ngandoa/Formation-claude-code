# LAB FINAL — MODULE 04

## Auditer un projet Python avec le Skill audit-python

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3 ; Claude Code ; travail en lecture seule.  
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

Dans le ZIP, entre dans `02_EXERCICES/gestion-etudiants/`.

| Fichier | Rôle |
|---|---|
| `.claude/skills/audit-python/SKILL.md` | Skill **déjà fourni** avec frontmatter YAML et procédure |
| `CLAUDE.md` | Règles générales du projet |
| `statistiques.py` | Calcul d'une moyenne présentant un défaut connu |
| `tests/test_statistiques.py` | Deux tests dont un attend explicitement une exception |
| `main.py` et `etudiants.py` | Point d’entrée et données |

## Étape 1 — Observer un paradoxe : tests verts et bug existant

**À regarder :** [TERMINAL] dans `gestion-etudiants` ; [VS CODE] `statistiques.py`

1. Exécute le programme et les tests.
2. Lis `calculer_moyenne` ; déduis ce qui arrive quand `liste=[]`.
3. Lis `test_liste_vide` : explique pourquoi il réussit en attendant `ZeroDivisionError`.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python main.py
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** **2/2 tests passent**, mais le défaut de la liste vide reste présent.

## Étape 2 — Comprendre le Skill

**À regarder :** [VS CODE] `.claude/skills/audit-python/SKILL.md`

1. Lis le frontmatter (`name`, `description`, `disable-model-invocation`).
2. Lis les étapes de la `Procédure` et le `Format du rapport`.
3. Compare le rôle de ce Skill à celui de `CLAUDE.md`.

**Résultat / preuve à conserver :** Tu distingues instruction générale persistante et procédure d’audit spécialisée.

## Étape 3 — Lancer un audit sans changer le code

**À regarder :** [CLAUDE CODE]

1. Ouvre Claude Code à la racine du projet et demande `/audit-python`.
2. Si une exécution de tests est proposée, n’autorise que les commandes comprises.
3. Exige un résultat dans la conversation, sans création ni modification de fichiers.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
claude
```

**Prompt à proposer à Claude Code :**

> /audit-python

**Résultat / preuve à conserver :** Le rapport doit citer les fichiers parcourus, une preuve observable, les tests exécutés ou non, et un plan proposé.

## Étape 4 — Contrôler le diagnostic

**À regarder :** [VS CODE] `statistiques.py`, `tests/test_statistiques.py`

1. Compare les constats au code : une affirmation sans preuve n’est qu’une hypothèse.
2. Explique la différence entre test vert et besoin métier correctement traité.
3. Ne corrige **pas** `statistiques.py` dans ce module.

**Résultat / preuve à conserver :** Un constat de défaut liste vide avec cause (`len(notes)` vaut zéro) et preuve.

## Étape 5 — Remettre un rapport exploitable

**À regarder :** [VS CODE] créer manuellement `RAPPORT_ETUDIANT.md`

1. Après la session, rédige toi-même un rapport contenant résumé, architecture, problèmes, preuves, tests et plan d’amélioration.
2. Relis le Skill pour vérifier que sa consigne de lecture seule a été respectée.

**Résultat / preuve à conserver :** Rapport structuré ; fichiers sources inchangés.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Le Skill est identifié dans le bon chemin.
- [ ] Deux tests réussis sont correctement interprétés.
- [ ] L’analyse explique le défaut de liste vide sans l’avoir corrigé.
- [ ] Le rapport contient preuves et limites et n’a pas été écrit par le Skill.

## 3. Livrables à conserver

1. `RAPPORT_ETUDIANT.md` rédigé après l’audit.
2. Résultat des deux tests et synthèse des preuves.
3. Comparaison du Skill et de `CLAUDE.md`.

## 4. En cas de difficulté

Ne transforme pas l’audit en correction de code. Si `/audit-python` ne se déclenche pas, vérifie le chemin `.claude/skills/audit-python/SKILL.md` et le démarrage de Claude Code dans le projet.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
