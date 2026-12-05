# Module 10 — Guide de suivi étudiant fondé sur le vrai projet

**Formation :** TeachMeMore — Claude Code  
**Support vidéo :** PowerPoint synchronisé de 32 diapositives / 8 vidéos.  
**Projet :** `teachmemore-automated-auditor`.

## Comment suivre les vidéos déjà enregistrées

- **POWERPOINT** : regarde le schéma, la définition ou la commande visible sur la slide.
- **VS CODE** : mets la vidéo en pause et ouvre le fichier indiqué. Lis les champs/fonctions précisés ; un élément marqué « correction » **n’existe pas encore** dans la version étudiant.
- **TERMINAL** : ouvre PowerShell dans le dossier `teachmemore-automated-auditor` ; exécute uniquement les commandes adaptées à l’état de ton projet.
- **CLAUDE CODE** : les commandes `claude` nécessitent une installation et une authentification ; les exercices `--mock` fonctionnent sans IA une fois le code Python complété.

**Important :** Les repères ci-dessous correspondent aux diapositives et fichiers fournis, *pas à un minutage mesuré sur la vidéo finale*. Tu n’as pas à refaire la présentation : utilise ce guide comme compagnon pour savoir où regarder.

## Préparation

1. Décompresser `TeachMeMore_Module_10_Exercices_Etudiant.zip`.
2. Ouvrir le dossier `teachmemore-automated-auditor` dans VS Code.
3. Vérifier Python 3.11+ : `python --version`.
4. Ne pas copier la correction à la place du projet étudiant avant d’avoir tenté les exercices.

### Carte des fichiers

| Fichier réel | Rôle | Version étudiant |
|---|---|---|
| `CLAUDE.md` | Règles d’audit lecture seule | Présent et complet |
| `schema.json` | Champs et valeurs JSON attendus | Présent et complet |
| `fixtures/claude_valid.json` | Réponse simulée valide (`medium`) | Présent |
| `fixtures/claude_invalid.json` | Réponse simulée invalide (`unknown`) | Présent |
| `validator.py` | Contrôle du JSON et des règles métier | **À compléter**, `validate_envelope()` |
| `audit_runner.py` | Validation puis création du rapport | **À compléter**, `produce_report()` ; mode mock seulement |
| `tests/test_audit.py` | 12 tests unitaires | Présent |
| `.github/workflows/audit.yml` | Pipeline de test et simulation GitHub Actions | Présent |
| `reports/audit.json` | Résultat d’un mock accepté | **Non fourni initialement**, sera généré |

## Point de vigilance technique

Le README d’origine mentionne une commande `python audit_runner.py --live`. **Elle ne fonctionne pas dans la version étudiant**, car son CLI comporte `--mock` uniquement. Le mode live est disponible dans la **correction**, à consulter après les exercices. Les Skills, sous-agents, Hooks et serveurs MCP présentés comme rappels dans cette vidéo **ne sont pas des fichiers livrés dans le ZIP étudiant du module 10**.

## Vidéo 10.1 — Comprendre l’automatisation (slides 1 à 4)

### Slide 1 — Automatiser : qu’est-ce qui change ?

**À regarder : POWERPOINT.** Comprendre la différence entre une conversation Claude Code et une exécution orchestrée.

**Repère dans les fichiers :** Aucun fichier à modifier.

### Slide 2 — Workflow de l’audit automatisé

**À regarder : POWERPOINT + VS CODE.** Observer Python → Claude → validation → rapport.

**Repère dans les fichiers :** Lire `audit_runner.py` et `validator.py` (fonction à compléter).

### Slide 3 — Ce que l’IA fait — et ne fait pas

**À regarder : POWERPOINT.** L’IA propose ; le programme vérifie la structure ; l’humain décide.

**Repère dans les fichiers :** Comparer `CLAUDE.md` et `validator.py`.

### Slide 4 — Démonstration : parcourir le dépôt

**À regarder : VS CODE.** Identifier les fichiers de l’exercice avant toute modification.

**Repère dans les fichiers :** Lire `README.md`, `schema.json`, `fixtures/claude_valid.json`, `tests/test_audit.py`.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?

## Vidéo 10.2 — Lancer Claude Code sans dialogue (slides 5 à 8)

### Slide 5 — La commande claude -p

**À regarder : POWERPOINT puis TERMINAL.** Comparer `claude` et `claude -p`.

**Repère dans les fichiers :** Commande illustrative : `claude --version` ; CLI Claude Code requise.

### Slide 6 — Limiter les outils et les autorisations

**À regarder : POWERPOINT.** Reconnaître `--tools "Read"`, `--permission-mode plan`.

**Repère dans les fichiers :** La commande construite en mode live est visible dans `audit_runner.py` **corrigé**, `run_claude()`.

### Slide 7 — Capturer résultat et code de sortie

**À regarder : POWERSHELL.** Identifier `$LASTEXITCODE`, le résultat et la gestion d’erreur.

**Repère dans les fichiers :** Observer le traitement de `proc.returncode` dans `audit_runner.py` corrigé.

### Slide 8 — Démonstration : exécution ponctuelle

**À regarder : TERMINAL / CLAUDE CODE.** Tester une commande de lecture lorsque Claude Code est installé.

**Repère dans les fichiers :** `claude -p "Résume README.md" --tools "Read" --permission-mode plan` ; nécessite connexion.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?

## Vidéo 10.3 — Structurer les réponses JSON (slides 9 à 12)

### Slide 9 — Texte libre ou structure JSON ?

**À regarder : POWERPOINT.** Comparer texte libre et JSON exploitable.

**Repère dans les fichiers :** Ouvrir `schema.json` pour la structure cible.

### Slide 10 — Enveloppe Claude et structured_output

**À regarder : POWERPOINT + VS CODE.** Repérer le champ `structured_output` distinct du champ `result`.

**Repère dans les fichiers :** Ouvrir `fixtures/claude_valid.json` ; chercher `structured_output`.

### Slide 11 — Schéma d’un constat

**À regarder : POWERPOINT + VS CODE.** Comprendre `id`, `severity`, `file`, `message`, `recommendation`.

**Repère dans les fichiers :** Comparer `schema.json` et `fixtures/claude_valid.json`.

### Slide 12 — Démonstration : lire un exemple JSON

**À regarder : VS CODE.** Comparer `medium` (valide) et `unknown` (invalide).

**Repère dans les fichiers :** Ouvrir les deux fichiers `fixtures/*.json`. La validation ne fonctionne qu’après implémentation.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?

## Vidéo 10.4 — Orchestration avec Python (slides 13 à 16)

### Slide 13 — Qui pilote le workflow ?

**À regarder : POWERPOINT + VS CODE.** Localiser l’entrée `main` et le traitement `produce_report`.

**Repère dans les fichiers :** Ouvrir `audit_runner.py` ; les fonctions sont incomplètes côté étudiant.

### Slide 14 — Traitement avec subprocess

**À regarder : POWERPOINT + CORRECTION VS CODE.** Observer la construction de la commande et la collecte stdout/stderr.

**Repère dans les fichiers :** Dans la correction : `audit_runner.py` → `run_claude()`.

### Slide 15 — Écrire un rapport atomiquement

**À regarder : POWERPOINT + CORRECTION VS CODE.** Expliquer fichier temporaire, validation préalable, puis `os.replace`.

**Repère dans les fichiers :** Dans la correction : `write_report_atomically()` et `produce_report()`.

### Slide 16 — Démonstration : exécuter en mock

**À regarder : TERMINAL (APRÈS CORRECTION).** Valide → rapport créé ; invalide → réponse rejetée.

**Repère dans les fichiers :** Commandes `python audit_runner.py --mock fixtures/claude_valid.json` puis `--mock fixtures/claude_invalid.json`.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?

## Vidéo 10.5 — Règles, Skills, agents, Hooks et MCP (slides 17 à 20)

### Slide 17 — Quatre mécanismes complémentaires

**À regarder : POWERPOINT.** Distinguer CLAUDE.md, Skill, sous-agent et Hook.

**Repère dans les fichiers :** Dans **ce** ZIP : seul `CLAUDE.md` est fourni. Skills/agents/Hooks : rappel des modules précédents.

### Slide 18 — MCP ajoute une connexion externe

**À regarder : POWERPOINT.** Reconnaître le rôle d’un serveur MCP externe.

**Repère dans les fichiers :** Aucun serveur MCP n’est fourni dans le projet du module 10 ; référence au module 7.

### Slide 19 — Ordre de confiance du workflow

**À regarder : POWERPOINT.** Comprendre qu’un dépôt lu par l’IA reste une source non fiable.

**Repère dans les fichiers :** Comparer `CLAUDE.md` et `validator.py` corrigé.

### Slide 20 — Démonstration : règles de projet

**À regarder : VS CODE.** Lire les règles de projet et constater qu’une règle ne remplace pas un contrôle.

**Repère dans les fichiers :** Ouvrir `CLAUDE.md`, puis `validator.py`.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?

## Vidéo 10.6 — CI/CD GitHub Actions (slides 21 à 24)

### Slide 21 — Une pipeline reproductible

**À regarder : POWERPOINT.** Lire la succession checkout → Python → tests → mock → artifact.

**Repère dans les fichiers :** Ouvrir `.github/workflows/audit.yml`.

### Slide 22 — GitHub Actions : job de validation

**À regarder : POWERPOINT + VS CODE.** Associer le schéma de la slide aux clés du vrai workflow.

**Repère dans les fichiers :** Repérer `on`, `jobs`, `steps`, `uses`, `run` dans `.github/workflows/audit.yml`.

### Slide 23 — Passer au mode live : décision explicite

**À regarder : POWERPOINT.** Comprendre secrets, coûts et risques de la session connectée.

**Repère dans les fichiers :** `audit_runner.py` étudiant ne propose **pas** `--live` ; option présente dans la correction uniquement.

### Slide 24 — Démonstration : lire le workflow YAML

**À regarder : VS CODE.** Suivre chaque étape du YAML, sans supposer de CI réellement exécutée.

**Repère dans les fichiers :** Lire entièrement `.github/workflows/audit.yml` ; exécution sur GitHub non vérifiée.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?

## Vidéo 10.7 — Robustesse, sécurité et échecs (slides 25 à 28)

### Slide 25 — Trois familles d’échecs

**À regarder : POWERPOINT + VS CODE.** Différencier erreur Claude, JSON incorrect et validation métier.

**Repère dans les fichiers :** Comparer `AuditValidationError` et `AuditExecutionError` (correction).

### Slide 26 — Limiter le temps, les tours et le budget

**À regarder : POWERPOINT + CORRECTION VS CODE.** Voir les options max-turns, timeout et budget estimé.

**Repère dans les fichiers :** `audit_runner.py` corrigé : `run_claude()` ; le plafond budget est indicatif, pas une garantie absolue.

### Slide 27 — Refuser les commandes dangereuses

**À regarder : POWERPOINT.** Expliquer pourquoi limiter les outils en lecture et les permissions.

**Repère dans les fichiers :** `CLAUDE.md` et liste `cmd` de `run_claude()` dans la correction.

### Slide 28 — Démonstration : provoquer un échec

**À regarder : TERMINAL (APRÈS CORRECTION).** Voir la gravité inconnue provoquer le rejet.

**Repère dans les fichiers :** Lancer le mock invalide puis vérifier `$LASTEXITCODE` dans PowerShell.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?

## Vidéo 10.8 — Laboratoire final (slides 29 à 32)

### Slide 29 — Votre mission : un audit exploitable

**À regarder : POWERPOINT + VS CODE.** Identifier les deux fonctions à réaliser.

**Repère dans les fichiers :** `validator.py` → `validate_envelope()` ; `audit_runner.py` → `produce_report()`.

### Slide 30 — Ordre de travail recommandé

**À regarder : VS CODE + TERMINAL.** Lire tests, comparer fixtures, compléter validator puis runner.

**Repère dans les fichiers :** `tests/test_audit.py`, `fixtures/*.json`, `schema.json`.

### Slide 31 — Critères de réussite

**À regarder : TERMINAL.** 12 tests réussis, rapport valide et refus du JSON incorrect.

**Repère dans les fichiers :** `python -m unittest discover -s tests -v` puis deux commandes `--mock`.

### Slide 32 — Conclusion : industrialiser sans perdre le contrôle

**À regarder : POWERPOINT.** Résumer génération, validation, archivage et contrôle humain.

**Repère dans les fichiers :** Ouvrir `reports/audit.json` après mock valide ; absent du ZIP étudiant initial.

**Avant de continuer :** peux-tu reformuler ce qui était montré et retrouver dans les fichiers l’élément correspondant ?
## Laboratoire — déroulement concret

### Étape A — Comprendre les données

Ouvre `schema.json` : les gravités acceptées sont `low`, `medium`, `high`, `critical`. Ouvre `fixtures/claude_valid.json` : son premier constat utilise `medium`. Ouvre `fixtures/claude_invalid.json` : la gravité est `unknown`, donc invalide. Les deux fichiers utilisent une enveloppe avec le champ `structured_output`.

### Étape B — Implémenter le contrôle

Dans `validator.py`, complète `validate_envelope(payload)` pour vérifier une enveloppe dictionnaire, un `structured_output` dictionnaire, le projet non vide, le statut `ok` ou `review`, une liste `findings`, les champs obligatoires de chaque constat, les gravités autorisées, les IDs uniques et la cohérence du statut. Ne modifie pas le payload d’origine. La correction fournit une fonction `require_text()` et des constantes ; tu peux les découvrir *après* ta tentative.

### Étape C — Implémenter l’orchestrateur

Dans `audit_runner.py`, complète `produce_report(payload, output)` : appelle le validateur, puis écris le rapport dans `reports/audit.json` **seulement si la validation réussit**. Utilise un fichier temporaire dans le même dossier suivi de `os.replace()` pour éviter un rapport partiellement écrit.

### Étape D — Exécuter les contrôles dans PowerShell

```powershell
python -m unittest discover -s tests -v
python audit_runner.py --mock fixtures/claude_valid.json --output reports/audit.json
Get-Content reports/audit.json
python audit_runner.py --mock fixtures/claude_invalid.json --output reports/invalid.json
$LASTEXITCODE
```

**Attendu après correction :** 12 tests sur 12 réussis ; le mock valide produit `reports/audit.json` ; le mock invalide est refusé avec un code non nul, sans publier un rapport accepté. Avant correction, l’exécution échoue sur `NotImplementedError` : c’est intentionnel.

### Étape E — Comprendre la CI

Ouvre `.github/workflows/audit.yml` et suis les étapes `checkout`, `setup-python`, tests unitaires, mock valide et `upload-artifact`. C’est un exemple de workflow à déposer dans GitHub pour une exécution réelle ; les tests locaux ne démontrent pas qu’une pipeline distante a été déclenchée.

## Ce que le validateur garantit — et ce qu’il ne garantit pas

Le validateur rejette les **formats et valeurs non conformes** au contrat pédagogique. Il ne prouve **ni la réalité des vulnérabilités trouvées par Claude, ni l’exactitude des recommandations**. Une revue humaine et des contrôles techniques supplémentaires restent nécessaires.

## Autoévaluation

- Je peux dire pourquoi `structured_output` est utilisé plutôt qu’un texte libre.
- Je sais où sont définies les gravités autorisées.
- Je peux expliquer pourquoi `unknown` est rejeté.
- Je distingue `validator.py` (contrôle) de `audit_runner.py` (orchestration et publication).
- Je peux retrouver les 12 tests, lancer un mock valide et un mock invalide.
- Je comprends pourquoi `os.replace()` est utile et pourquoi le mode live n’est pas obligatoire pour réussir le lab.
