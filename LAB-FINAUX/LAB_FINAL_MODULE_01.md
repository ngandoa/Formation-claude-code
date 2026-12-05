# LAB FINAL — MODULE 01

## Diagnostiquer et corriger un calcul TTC

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3 ; Claude Code facultatif pour le diagnostic.  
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

| Fichier | Ce que tu dois y rechercher |
|---|---|
| `app.py` | Point d'entrée et affichage du prix calculé |
| `prix.py` | Fonction `total_ttc(prix_ht, taux_tva)` contenant le défaut |
| `tests/test_prix.py` | Trois tests de vérification du calcul |
| `RAPPORT_ETUDIANT.md` | Compte rendu à compléter |
| `EXERCICES.md` | Énoncé original de référence |

## Étape 1 — Comprendre la formule

**À regarder :** [DIAPO] Démonstration TTC, puis [VS CODE] `app.py` et `prix.py`

1. Identifie dans `app.py` les entrées utilisées pour l’exemple (100 € HT, TVA 20 %).
2. Calcule manuellement le résultat TTC : montant HT **plus** montant de TVA.
3. Ouvre `prix.py` ; relève l’opération arithmétique qui provoque le résultat erroné.

**Résultat / preuve à conserver :** Note le résultat attendu **120.00 EUR** et la ligne en cause.

## Étape 2 — Reproduire le défaut

**À regarder :** [TERMINAL] projet `projet_ttc`

1. Lance le programme ; relève la somme effectivement affichée.
2. Exécute ensuite les tests ; note les tests qui échouent sans les supprimer.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python app.py
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** Au départ, `app.py` affiche **80.00 EUR** et les tests TTC signalent l’erreur.

## Étape 3 — Obtenir un diagnostic avant modification

**À regarder :** [CLAUDE CODE] dans `projet_ttc`

1. Lance `claude` si l’outil est disponible et authentifié.
2. Demande une explication et un plan **sans aucune modification**.
3. Compare le diagnostic avec ta propre observation de la formule.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
claude
```

**Prompt à proposer à Claude Code :**

> Explore `app.py`, `prix.py` et les tests. Explique pourquoi le TTC est incorrect. Ne modifie aucun fichier. Propose un plan minimal de correction et les tests à relancer.

**Résultat / preuve à conserver :** Conserve l’explication de la cause et le plan proposé.

## Étape 4 — Corriger une seule fonction

**À regarder :** [VS CODE] `prix.py`, puis [TERMINAL]

1. Après validation de l’analyse, corrige uniquement la formule TTC.
2. Évite tout changement inutile dans les noms de fonctions ou dans les tests.
3. Relance le programme puis la suite de tests.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python app.py
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** `app.py` affiche **120.00 EUR** ; **3 tests sur 3** sont réussis.

## Étape 5 — Documenter la résolution

**À regarder :** [VS CODE] `RAPPORT_ETUDIANT.md`

1. Décris en trois parties le bug de départ, la modification réalisée et la preuve apportée par les tests.
2. Vérifie qu’aucune clé, aucun mot de passe ni donnée personnelle n’a été ajouté au projet.

**Résultat / preuve à conserver :** Rapport daté + fichiers corrigés ; aucune information secrète.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Le TTC de 100 € HT à 20 % est 120 €.
- [ ] La fonction `total_ttc` est corrigée sans changer son interface.
- [ ] Les trois tests réussissent.
- [ ] Le rapport explique la différence entre hypothèse et preuve.

## 3. Livrables à conserver

1. `prix.py` corrigé.
2. Capture ou copie des trois tests réussis.
3. `RAPPORT_ETUDIANT.md` complété.

## 4. En cas de difficulté

Si `python` est introuvable, essaie `py`. Si tu ne peux pas lancer Claude Code, l’exercice d’analyse peut être effectué manuellement ; l’essentiel est de comprendre le calcul.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
