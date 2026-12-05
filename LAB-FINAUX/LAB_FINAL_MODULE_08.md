# LAB FINAL — MODULE 08

## Moderniser une application Python avec Claude Code, Git et tests

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3 ; Git ; Claude Code ; projet `gestion-etudiants` étudiant.  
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
| `main.py` | Utilisation des fonctions du projet |
| `donnees.py` | Données fictives |
| `services.py` | Fonctions `moyenne`, `rechercher_etudiant`, `classement`, `statistiques` |
| `tests/test_services.py` | Dix tests définissant le contrat |
| `CLAUDE.md` | Règles de projet |
| `README_EXERCICE.md` | Énoncé original |

## Étape 1 — Créer un point de retour Git

**À regarder :** [TERMINAL] dans `gestion-etudiants`

1. Initialise Git si le dossier n’est pas déjà un dépôt.
2. Vérifie le statut et crée un commit initial pour pouvoir examiner les changements.
3. Ne publie pas les fichiers et ne configure aucun dépôt distant pour cet exercice.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
git init
git status
git add .
git commit -m "etat initial laboratoire module 8"
```

**Résultat / preuve à conserver :** Un état initial local est conservé ; configure `git user.name`/`user.email` si Git le demande.

## Étape 2 — Diagnostiquer sans modifier

**À regarder :** [VS CODE] `services.py` et tests ; [CLAUDE CODE]

1. Observe les quatre fonctions et leurs valeurs renvoyées.
2. Lance les tests et relève les résultats exacts.
3. Demande à Claude Code une cartographie et un plan, sans modification.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
```

**Prompt à proposer à Claude Code :**

> Lis les fonctions de services.py, CLAUDE.md et les 10 tests. Sans modifier les fichiers, classe les problèmes par risque, donne la preuve et propose un ordre minimal de correction.

**Résultat / preuve à conserver :** Au départ : **5 tests réussissent**, **3 échecs et 2 erreurs**.

## Étape 3 — Corriger les fonctions métier

**À regarder :** [VS CODE] `services.py`

1. Dans `moyenne`, traiter la liste vide par `None`.
2. Dans `classement`, trier par note **décroissante**, puis nom **croissant**.
3. Dans `rechercher_etudiant`, refuser les identifiants invalides (notamment `True`, zéro ou négatif).
4. Retourner des **copies de dictionnaires** plutôt que des références aux données internes.
5. Faire en sorte que `statistiques([])` retourne effectif zéro, moyenne `None` et classement vide.

**Résultat / preuve à conserver :** Les tests métiers couvrent chacun de ces points ; n’altère pas leur logique pour masquer un défaut.

## Étape 4 — Vérifier l’absence d’effets de bord

**À regarder :** [VS CODE] `test_recherche_retour_copie` et `test_classement_retour_copies`

1. Lis les deux tests qui modifient une fiche renvoyée par la fonction.
2. Explique pourquoi `return etudiant` expose la donnée interne alors que `return dict(etudiant)` retourne une copie.
3. Vérifie également la copie des éléments d’une liste de classement et pas seulement de la liste elle-même.

**Résultat / preuve à conserver :** Les données internes restent intactes après modification d’un résultat renvoyé.

## Étape 5 — Terminer par des preuves Git et tests

**À regarder :** [TERMINAL]

1. Relance tous les tests et le programme.
2. Examine `git diff` ; refuse toute modification non justifiée.
3. Demande une revue de code en lecture seule, puis crée un commit descriptif après vérification.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
python main.py
git diff
git status
```

**Résultat / preuve à conserver :** **10 tests sur 10** ; diff clair, sans dépendance supplémentaire.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Toutes les interfaces des fonctions sont préservées.
- [ ] Les cas limites et ex æquo sont couverts.
- [ ] Les résultats retournés ne permettent pas de modifier les données internes.
- [ ] 10/10 tests et revue de `git diff`.

## 3. Livrables à conserver

1. `services.py` corrigé et tests exécutés.
2. Résumé du plan, captures des résultats et `git diff`.
3. Commit local descriptif après validation.

## 4. En cas de difficulté

L’exercice ne demande pas de passer en mode permissions désactivées. Un agent peut proposer des refactorings inutiles : conserve les signatures et les changements strictement nécessaires.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
