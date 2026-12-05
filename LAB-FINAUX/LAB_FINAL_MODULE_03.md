# LAB FINAL — MODULE 03

## Créer des règles CLAUDE.md et classer des étudiants

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3 et Claude Code ; dépôt `gestion-etudiants` du module 3.  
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

| Fichier | Fonction |
|---|---|
| `main.py` | Programme principal |
| `etudiants.py` | Liste de données fictives |
| `statistiques.py` | `calculer_moyenne` et `classer_etudiants` (`NotImplementedError` au départ) |
| `tests/test_statistiques.py` | Six tests définissant les résultats |
| `CLAUDE.md` | **À créer** à la racine du projet |

## Étape 1 — Inspecter le projet et les tests

**À regarder :** [VS CODE] `main.py`, `etudiants.py`, `statistiques.py`, `tests/test_statistiques.py`

1. Identifie les fonctions déjà opérationnelles et celle qui manque.
2. Lis les tests avant d’implémenter : ils imposent un tri décroissant des notes, puis le nom et l’identifiant en cas d’égalité.
3. Lance les tests de départ.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python main.py
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** Les deux tests de moyenne passent ; les quatre tests de classement échouent au départ.

## Étape 2 — Créer les règles de projet

**À regarder :** [VS CODE] nouveau fichier `CLAUDE.md`

1. Crée `CLAUDE.md` à la racine du dossier, au même niveau que `main.py`.
2. Écris une présentation du projet, ses fichiers et les conventions Python.
3. Ajoute les exigences vérifiables : ne pas changer les signatures, ne pas muter les données et lancer `unittest` après modification.

**Résultat / preuve à conserver :** Fichier rédigé, précis, sans instructions contradictoires.

## Étape 3 — Faire relire les règles et préparer le plan

**À regarder :** [CLAUDE CODE] dans `gestion-etudiants`

1. Ouvre une session dans le dossier du projet.
2. Si ta version le prend en charge, utilise `/init` uniquement comme aide au démarrage puis relis `CLAUDE.md` ; sinon conserve ton fichier manuel.
3. Demande à Claude de reformuler les règles, puis un plan **sans modification**.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
claude
```

**Prompt à proposer à Claude Code :**

> Lis CLAUDE.md, statistiques.py, etudiants.py et les tests. Résume les règles du projet puis propose un plan précis pour implémenter classer_etudiants sans modifier les fichiers.

**Résultat / preuve à conserver :** Le plan mentionne un tri stable par **note descendante, nom ascendant, identifiant ascendant**, et la liste vide.

## Étape 4 — Implémenter le classement

**À regarder :** [VS CODE] `statistiques.py`

1. Implémente `classer_etudiants(etudiants)` sans trier la liste reçue sur place.
2. Assure-toi que `[]` renvoie `[]`.
3. En cas d’égalité des notes, applique un ordre déterministe par nom puis identifiant.

**Résultat / preuve à conserver :** Le résultat affiche **Benoît 18**, **Alice 15**, **David 15**, **Chloé 12** pour les données du lab.

## Étape 5 — Démontrer que la correction respecte le contrat

**À regarder :** [TERMINAL] et [VS CODE] tests

1. Exécute tous les tests ; observe le test qui vérifie que la liste d’entrée n’est pas modifiée.
2. Relance `main.py` et compare l’affichage aux critères.
3. Complète un fichier `RAPPORT_ETUDIANT.md` avec les preuves.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
python main.py
```

**Résultat / preuve à conserver :** **6 tests sur 6** réussissent, classement cohérent, aucune mutation des données d’entrée.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] `CLAUDE.md` explique le projet et les contraintes.
- [ ] Le tri descend par note et départage correctement les ex æquo.
- [ ] La liste vide est gérée et l’entrée n’est pas modifiée.
- [ ] Six tests réussis.

## 3. Livrables à conserver

1. `CLAUDE.md` et `statistiques.py`.
2. Résultat de `python main.py`.
3. Journal des tests et court rapport de synthèse.

## 4. En cas de difficulté

Le fichier `CLAUDE.md` est absent du ZIP étudiant : **c’est une partie de l’exercice**, pas une erreur dans l’archive. Ne remplace pas les tests pour les faire réussir.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
