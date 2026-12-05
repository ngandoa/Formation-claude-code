# LAB FINAL — MODULE 02

## Prendre en main Claude Code et fiabiliser le calcul d’une moyenne

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3 ; Claude Code installé et authentifié pour les prompts interactifs.  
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

Le ZIP étudiant contient **deux dossiers** : `projet_decouverte/` pour observer un petit programme et `lab_moyenne/` pour le laboratoire final.

| Fichier | À observer |
|---|---|
| `projet_decouverte/app.py` | Point d'entrée de découverte et lecture de code |
| `lab_moyenne/notes.py` | Fonction `calculer_moyenne` à corriger |
| `lab_moyenne/test_notes.py` | Trois cas de test, dont la liste vide |
| `lab_moyenne/README.md` | Consignes originales de l'exercice |

## Étape 1 — Explorer les fichiers sans modifier

**À regarder :** [VS CODE] `projet_decouverte/app.py` et `lab_moyenne/notes.py`

1. Ouvre les deux projets ; distingue le programme de découverte du lab à corriger.
2. Dans `notes.py`, retrouve la fonction `calculer_moyenne(notes)` et explique le sens de `sum(notes)` puis `len(notes)`.
3. Demande à Claude Code une explication avant toute action.

**Prompt à proposer à Claude Code :**

> Explique la fonction `calculer_moyenne` à un débutant et identifie ses entrées et sorties. Ne modifie aucun fichier.

**Résultat / preuve à conserver :** Ta synthèse nomme l’entrée, le calcul et le cas problématique.

## Étape 2 — Observer l’échec initial

**À regarder :** [TERMINAL] se placer dans `lab_moyenne`

1. Vérifie que PowerShell pointe bien dans le dossier contenant `notes.py`.
2. Lance le script puis les tests en notant la nature de l’exception.
3. Ne corrige pas directement le test qui attend une `ValueError`.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python notes.py
python -m unittest -v
```

**Résultat / preuve à conserver :** La fonction provoque initialement une **ZeroDivisionError** sur une liste vide ; seulement **2/3 tests** réussissent.

## Étape 3 — Faire planifier une correction limitée

**À regarder :** [CLAUDE CODE] dans `lab_moyenne`

1. Décris le besoin précis : une moyenne numérique pour une liste non vide et une erreur métier explicite pour une liste vide.
2. Demande d’abord un plan et compare-le avec `test_notes.py`.

**Prompt à proposer à Claude Code :**

> Analyse la fonction calculer_moyenne et les trois tests. Propose, sans modifier les fichiers, un plan minimal pour lever ValueError avec un message contenant « liste des notes » lorsque la liste est vide.

**Résultat / preuve à conserver :** Le plan respecte le comportement des deux cas valides et le message attendu par le troisième test.

## Étape 4 — Appliquer et tester

**À regarder :** [VS CODE] `notes.py`, puis [TERMINAL]

1. Modifie uniquement la fonction concernée, après avoir compris le plan.
2. Vérifie le cas `[12, 15, 18]`, le cas `[14]`, puis `[]`.
3. Lance tous les tests.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest -v
```

**Résultat / preuve à conserver :** **3/3 tests réussissent** ; la liste vide produit une `ValueError` cohérente.

## Étape 5 — Savoir expliquer les permissions

**À regarder :** [CLAUDE CODE] et [PREUVE]

1. Repère dans Claude Code la différence entre demander une explication et demander une édition.
2. Relis tout changement proposé avant de l’approuver.
3. Rédige un bref compte rendu de la méthode utilisée.

**Résultat / preuve à conserver :** Tu sais expliquer pourquoi on ne laisse pas un agent modifier tout le projet sans contrôle.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Trois tests réussis depuis `lab_moyenne`.
- [ ] La fonction ne divise plus par zéro sur `[]`.
- [ ] Une `ValueError` portant la mention demandée est levée sur une liste vide.
- [ ] Les changements sont limités à `notes.py`.

## 3. Livrables à conserver

1. `notes.py` modifié.
2. Résultat des trois tests.
3. Bref compte rendu du diagnostic, du plan et de l’approbation des modifications.

## 4. En cas de difficulté

Si `python -m unittest -v` n’identifie pas les tests, vérifie que tu es bien dans `lab_moyenne` (et pas à la racine des deux dossiers).

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
