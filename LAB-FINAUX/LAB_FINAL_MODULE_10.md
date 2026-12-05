# LAB FINAL — MODULE 10

## Construire un auditeur automatisé avec validation de JSON

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3.11+ ; aucun compte Claude nécessaire pour le mode `--mock`.  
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
| `schema.json` | Structure attendue du rapport : `project`, `status`, `findings` |
| `fixtures/claude_valid.json` | Simulation de réponse conforme |
| `fixtures/claude_invalid.json` | Simulation de réponse erronée |
| `validator.py` | **À compléter** : fonction `validate_envelope` |
| `audit_runner.py` | **À compléter** : fonction `produce_report` |
| `tests/test_audit.py` | 12 tests unitaires de validation et d'écriture |
| `.github/workflows/audit.yml` | Workflow CI de l'audit |
| `CLAUDE.md` | Instructions de projet |

## Étape 1 — Comprendre les trois couches : données, contrat, vérification

**À regarder :** [VS CODE] `schema.json` et les deux `fixtures/*.json`

1. Lis le schéma : `project` est une chaîne, `status` vaut `ok` ou `review`, `findings` est une liste de constats.
2. Chaque constat exige `id`, `severity`, `file`, `message`, `recommendation`.
3. Les gravités autorisées sont `low`, `medium`, `high`, `critical`.
4. Compare les deux fixtures et identifie la gravité inattendue dans la version invalide.

**Résultat / preuve à conserver :** Tu peux expliquer pourquoi une « fixture » est un exemple de test et pourquoi `schema.json` est le contrat.

## Étape 2 — Reproduire les TODO initiaux

**À regarder :** [TERMINAL] et [VS CODE] `validator.py`, `audit_runner.py`

1. Lance les tests avant de coder.
2. Lis les TODO de `validate_envelope` et `produce_report`.
3. Explique le rôle distinct des deux fonctions : valider d’abord, écrire le rapport ensuite.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** Le point de départ comporte **1/12 test réussi** ; 1 échec et 10 erreurs sont attendus.

## Étape 3 — Implémenter validate_envelope

**À regarder :** [VS CODE] `validator.py`

1. Refuse une entrée qui n’est pas un dictionnaire et l’absence de `structured_output` sous forme de dictionnaire.
2. Valide `project`, `status` et `findings` puis tous les champs de chaque constat.
3. Refuse une gravité inconnue, un identifiant répété et un statut `ok` contradictoire avec une liste non vide de constats.
4. Retourne un dictionnaire normalisé sans modifier le paramètre d’entrée.
5. Lève `AuditValidationError` pour les données refusées.

**Résultat / preuve à conserver :** Les tests de validation, de doublons et de non-mutation passent.

## Étape 4 — Écrire un rapport sans laisser de fichier incomplet

**À regarder :** [VS CODE] `audit_runner.py`

1. Dans `produce_report`, appelle d’abord `validate_envelope`.
2. Crée le dossier de destination s’il manque.
3. Écris le JSON normalisé dans un fichier temporaire **dans le même dossier**, puis remplace atomiquement le rapport avec `os.replace`.
4. Si la validation échoue, n’écrase jamais un rapport préexistant.

**Résultat / preuve à conserver :** Les tests d’écriture atomique et de préservation de l’ancien rapport réussissent.

## Étape 5 — Tester le scénario correct et celui qui doit échouer

**À regarder :** [TERMINAL] depuis `teachmemore-automated-auditor`

1. Exécute les douze tests.
2. Lance le mode `--mock` sur la fixture valide, puis ouvre `reports/audit.json`.
3. Lance le mode `--mock` sur la fixture invalide et confirme le rejet explicite ; ne confonds pas refus attendu et panne logicielle.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
python audit_runner.py --mock fixtures/claude_valid.json --output reports/audit.json
python audit_runner.py --mock fixtures/claude_invalid.json --output reports/audit_invalid.json
```

**Résultat / preuve à conserver :** **12/12 tests** ; rapport JSON valable enregistré ; mauvaise gravité refusée.

## Étape 6 — Distinguer extension réelle et simulation

**À regarder :** [DIAPO] automatisation, [VS CODE] `.github/workflows/audit.yml`

1. Explique que `--mock` lit des fichiers préparés, sans requête à Claude Code.
2. Lis le workflow CI et identifie l’étape qui doit exécuter les tests sans secrets.
3. Le mode `--live` n’existe **pas encore** dans `audit_runner.py` étudiant : il relève de la correction/extension. Ne lance pas `--live` sur le squelette en espérant qu’il fonctionne.

**Résultat / preuve à conserver :** Tu peux justifier pourquoi les tests en mode mock précèdent l’automatisation authentifiée.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Le validateur rejette les schémas incorrects, gravités inconnues et doublons.
- [ ] L’entrée n’est jamais modifiée par validate_envelope.
- [ ] L’écriture est atomique et préserve le rapport antérieur en cas de refus.
- [ ] 12 tests réussissent ; les deux fixtures produisent les comportements attendus.
- [ ] Le mode mock fonctionne sans authentification ni appel IA.

## 3. Livrables à conserver

1. `validator.py` et `audit_runner.py` terminés.
2. Sortie des 12 tests et deux démonstrations de fixtures.
3. `reports/audit.json` valide et explication du rejet de l’autre.

## 4. En cas de difficulté

Le `README.md` étudiant évoque un mode `--live` facultatif, mais le parseur livré dans **la version étudiant** ne connaît que `--mock` ; ne cherche pas à l’utiliser avant de passer à la correction. La validation JSON ne garantit pas l’exactitude des constats de Claude Code.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
