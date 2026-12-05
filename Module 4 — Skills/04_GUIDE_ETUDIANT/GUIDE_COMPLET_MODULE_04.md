# Module 4 — Guide de suivi étudiant fondé sur les fichiers réels

**Sujet :** Skills Claude Code · **Support de référence :** PowerPoint original à 16 slides · **Projet :** `gestion-etudiants`.

> Ce guide accompagne une **vidéo déjà enregistrée**. Il ne contient pas de consignes de tournage. Les transitions écrites sont des repères de consultation : elles ne prétendent pas indiquer le minutage exact de la vidéo.

## Préparer ton environnement

1. Décompresser `TeachMeMore_Module_04_Exercices_Etudiant.zip`.
2. Ouvrir le dossier `gestion-etudiants` dans VS Code.
3. Vérifier Python avec `python --version` puis `python main.py`.
4. Ouvrir Claude Code depuis ce dossier avec `claude`.

## Quel écran regarder ?

| Slide | Sujet | Écran à consulter | Repère précis |
|---:|---|---|---|
| 1 | Introduction aux Skills | **PowerPoint** | Retenir l’objectif du module ; aucun fichier nécessaire. |
| 2 | Objectifs | **PowerPoint** | Identifier les quatre temps : comprendre, créer, tester, améliorer. |
| 3 | Un Skill, c’est quoi ? | **PowerPoint + VS Code** | Comparer une procédure réutilisable avec un prompt répété ; ensuite repérer `.claude/skills/audit-python/SKILL.md`. |
| 4 | Trois concepts. Trois rôles. | **PowerPoint + VS Code** | Lire `CLAUDE.md` (règles générales) puis `SKILL.md` (procédure spécialisée) ; le sous-agent est étudié au module 5. |
| 5 | Anatomie d’un Skill | **VS Code** | Ouvrir `.claude/skills/audit-python/SKILL.md` dans l’arborescence du projet. Chemin exact visible dans l’explorateur. |
| 6 | Deux zones dans SKILL.md | **VS Code** | Dans `SKILL.md`, lire le YAML entre `---`, puis `# Audit Python TeachMeMore`, `## Mission`, `## Procédure`, `## Format du rapport`. |
| 7 | Contrôler le déclenchement | **VS Code puis Claude Code** | Repérer `disable-model-invocation: true` dans `SKILL.md`, puis saisir `/audit-python` dans Claude Code ouvert à la racine du projet. |
| 8 | Notre Skill : audit-python | **PowerPoint puis VS Code** | Lire dans `SKILL.md` les étapes 1–5 de `## Procédure` ; l’audit inspecte mais ne modifie pas. |
| 9 | Ce que l’on interdit | **PowerPoint + VS Code** | Dans `SKILL.md`, retrouver les phrases « Ne crée, ne modifie, ne supprime aucun fichier » et « sans écrire sur disque ». Une instruction ne remplace pas les permissions. |
| 10 | Tester le Skill en situation | **Claude Code + VS Code** | Lancer `/audit-python`, puis observer les fichiers cités dans le rapport. Ouvrir `statistiques.py`, fonction `calculer_moyenne`, pour vérifier le constat. |
| 11 | Un audit fiable distingue les preuves | **VS Code + terminal** | Comparer `statistiques.py` (`sum(notes) / len(notes)`) et `tests/test_statistiques.py` (`test_liste_vide`). Un test peut réussir tout en documentant un bug. |
| 12 | LAB : auditer gestion-etudiants | **Terminal + VS Code** | Exécuter `python main.py`, puis `python -m unittest discover -s tests -v`. Ouvrir ensuite `etudiants.py`, `statistiques.py`. |
| 13 | Le parcours étudiant | **Claude Code** | Dans le dossier `gestion-etudiants`, saisir `claude`, puis `/audit-python`; contrôler le rapport ; affiner `SKILL.md` seulement si demandé par l’exercice. |
| 14 | Livrable attendu | **Document de l’étudiant** | Créer soi-même `RAPPORT_ETUDIANT.md` à partir de la sortie de Claude : résumé, architecture, anomalies, tests, améliorations. Le Skill ne doit rien écrire. |
| 15 | Synthèse | **PowerPoint** | Vérifier : savoir créer, déclencher, évaluer, améliorer une procédure. |
| 16 | Prochain module | **PowerPoint** | Comprendre que le module 5 portera sur la délégation à un sous-agent. |

## Chemins vérifiés dans le projet fourni

```text
gestion-etudiants/
├── CLAUDE.md
├── README.md
├── main.py
├── etudiants.py
├── statistiques.py
├── tests/test_statistiques.py
└── .claude/skills/audit-python/SKILL.md
```

## Parcours pratique dans le bon ordre

### 1 — Voir le programme normal (slide 12)
Ouvre `main.py` et `etudiants.py`. Dans PowerShell, exécute `python main.py`. La moyenne normale affichée est `15.00/20`.

### 2 — Comprendre la procédure (slides 5 à 9)
Ouvre `.claude/skills/audit-python/SKILL.md`. Lis l’en-tête YAML, puis les rubriques `Mission`, `Procédure`, `Format du rapport`, `Limites`. Compare avec `CLAUDE.md`.

### 3 — Observer un défaut caché (slides 10 à 12)
Dans `statistiques.py`, repère `return sum(notes) / len(notes)`. Une liste vide provoque `ZeroDivisionError`. Puis ouvre `tests/test_statistiques.py` : le test `test_liste_vide` **attend** cette erreur.

### 4 — Comprendre des tests verts (slides 11 à 12)
Dans PowerShell :

```powershell
python -m unittest discover -s tests -v
```

Deux tests passent. Cela ne signifie pas que le code gère correctement la liste vide : un des tests documente seulement l’erreur actuelle.

### 5 — Lancer le Skill (slides 10, 13)
Dans Claude Code :

```text
/audit-python
```

Lis le rapport, contrôle chaque constat avec les fichiers cités et note si les tests ont réellement été exécutés. Claude peut demander une permission : vérifie-la avant de répondre.

### 6 — Produire ton rapport (slide 14)
Dans ton éditeur, rédige toi-même `RAPPORT_ETUDIANT.md` à partir de la sortie de l’agent. **Le Skill d’audit ne doit pas écrire sur disque.**

### 7 — Améliorer le Skill (slides 13 à 15)
Édite uniquement `.claude/skills/audit-python/SKILL.md` pour exiger des preuves et distinguer hypothèses et erreurs. Relance `/audit-python` et compare.

## Exercices et correction
- Consignes : `02_EXERCICES/ENONCE_EXERCICES.md`.
- Correction à consulter après le travail : `03_CORRECTION/CORRECTION_DETAILLEE.md`.
- Prompts : `05_PROMPTS/PROMPTS_MODULE_04.md`.

## À retenir
Le succès des tests n’implique pas que le besoin métier soit satisfait. Ce module enseigne **un audit en lecture seule**, pas une réparation automatisée.
