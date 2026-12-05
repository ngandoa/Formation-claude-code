# LAB FINAL — MODULE 06

## Protéger les fichiers avec PreToolUse et journaliser avec PostToolUse

**Formation :** TeachMeMore — Claude Code de zéro à expert  
**Type :** travail pratique autonome sur le projet étudiant fourni.  
**Prérequis spécifiques :** Python 3 ; Claude Code ; créer les Hooks dans le projet étudiant.  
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

| Fichier | Statut initial |
|---|---|
| `.claude/settings.json` | **À créer** |
| `.claude/hooks/proteger_fichiers.py` | **À créer** |
| `.claude/hooks/journaliser_modifications.py` | **À créer** |
| `tests/test_hooks.py` | **Fourni** : tests automatiques du comportement attendu |
| `.claude/hook-logs/edits.jsonl` | **Généré par le Hook** pendant les tests, ne pas recopier |
| `statistiques.py` | Fichier de démonstration autorisé |

## Étape 1 — Comprendre les événements et les tests

**À regarder :** [DIAPO] PreToolUse/PostToolUse, [VS CODE] `tests/test_hooks.py`

1. Lis les tests avant de créer les scripts : quelles entrées JSON leur sont fournies ?
2. Repère `tool_input.file_path`, le refus de `.env`, les chemins `secrets\` et `../test.py`.
3. Repère l’appel au journal et le chemin `edits.jsonl`.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
```

**Résultat / preuve à conserver :** Les tests métier passent mais les tests des Hooks manquants ne sont pas tous réussis (6/8 au départ).

## Étape 2 — Coder le blocage des chemins sensibles

**À regarder :** [VS CODE] `.claude/hooks/proteger_fichiers.py`

1. Crée un script Python lisant **un JSON sur stdin**.
2. Extrais le chemin demandé en traitant les séparateurs Windows et Linux ainsi que les traversées `../`.
3. Autorise un fichier normal avec code 0 ; refuse `.env`, `.env.local`, `secrets/`, `.git/`, une traversée et le JSON invalide avec code 2.
4. Écris un message de refus bref sur stderr, sans afficher de secrets.

**Résultat / preuve à conserver :** Les tests du Hook PreToolUse doivent vérifier codes de retour 0 et 2.

## Étape 3 — Coder la journalisation sans secrets

**À regarder :** [VS CODE] `.claude/hooks/journaliser_modifications.py`

1. Lis sur stdin les métadonnées de l’événement.
2. Enregistre uniquement la date et/ou le type d’outil et le **chemin** modifié ; jamais le contenu du fichier.
3. Crée le dossier `.claude/hook-logs` si nécessaire et ajoute une entrée JSON par ligne dans `edits.jsonl`.

**Résultat / preuve à conserver :** Une entrée finale est lisible en JSON ; la clé `file` contient `statistiques.py` dans le test fourni.

## Étape 4 — Déclarer les événements dans settings.json

**À regarder :** [VS CODE] `.claude/settings.json`

1. Configure `PreToolUse` pour les outils d’édition concernés et le script de protection.
2. Configure `PostToolUse` pour journaliser les modifications réussies.
3. Utilise un appel Python compatible avec ton environnement et vérifie que le JSON est valide.

**Résultat / preuve à conserver :** Configuration lisible par Claude Code, sans commande dangereuse ni chemin contenant des secrets.

## Étape 5 — Exécuter les vérifications et tester sur fichiers fictifs

**À regarder :** [TERMINAL] et [CLAUDE CODE]

1. Exécute la suite de tests complète.
2. Redémarre Claude Code ; inspecte la configuration avec `/hooks` si la commande est disponible dans ta version.
3. Demande une petite modification de `statistiques.py` puis une modification d’un **fichier factice `.env` sans secret** : observe l’autorisation puis le blocage.
4. Ouvre le journal généré et vérifie qu’aucun contenu de fichier ne s’y trouve.

**Commandes (PowerShell depuis le dossier indiqué) :**

```powershell
python -m unittest discover -s tests -v
claude
```

**Résultat / preuve à conserver :** **8 tests sur 8** ; Hook normal autorisé, fichier sensible refusé, journal présent.

## 2. Critères d’acceptation (cocher après vérification)

- [ ] Le Hook rejette chemins sensibles et JSON invalide.
- [ ] Les chemins Windows et traversal sont contrôlés.
- [ ] La journalisation ne conserve pas les contenus.
- [ ] Les huit tests passent.
- [ ] Une démonstration de blocage réel est réalisée sur un fichier factice sans secret.

## 3. Livrables à conserver

1. `.claude/settings.json`, scripts Python des deux Hooks.
2. Résultat des huit tests.
3. Extrait anonymisé de `edits.jsonl` et capture du blocage sur fichier factice.

## 4. En cas de difficulté

Si les tests semblent ne pas réussir alors que des lignes « OK » apparaissent, vérifie le code de sortie et les messages complets du terminal. Ne lance jamais ces essais sur de vrais secrets.

## 5. Avant de consulter la correction

Explique en quelques phrases **ce qui était défectueux ou absent au départ**, **ce que tu as modifié ou produit**, **les preuves qui confirment ton résultat** et **les limites de ta vérification**. Compare ensuite avec la correction du module, sans écraser ton propre travail.
