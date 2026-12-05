# Module 03 — Guide étudiant fondé sur les fichiers du projet

**Thème :** Maîtriser le contexte et les instructions avec `CLAUDE.md`.
**Support d’origine :** `TeachMeMore_Claude_Code_Module_03_Premium.pptx` — **20 diapositives / 6 leçons**.
**Projet complémentaire créé pour le lab :** `gestion-etudiants`.

> Ce guide accompagne une vidéo déjà enregistrée. Il indique **quelle ressource consulter** lorsque le formateur mentionne du code. Les écrans réels de la vidéo n’ayant pas été analysés, aucun minutage ou changement d’écran n’est affirmé.

## Avant de commencer

Décompresse `TeachMeMore_Module_03_Exercices_Etudiant.zip`. Ouvre le dossier `gestion-etudiants` dans VS Code. Prépare PowerShell et Claude Code. Les scripts sont des ressources complémentaires conçues pour correspondre au laboratoire présenté en slides 14–18, et non une copie certifiée du projet vidéo.

```powershell
python --version
python -m unittest discover -s tests -v
```

**Important :** la version étudiant échoue volontairement sur `classer_etudiants`. Ne modifie pas les tests pour les faire passer.


## Leçon 3.1 — Contexte et mémoire

### Slide 1 — Regarde : **POWERPOINT**

Couverture : objectifs du module.

### Slide 2 — Regarde : **POWERPOINT**

Six leçons et fil rouge.

### Slide 3 — Regarde : **POWERPOINT**

Contexte de session vs instructions persistantes.

### Slide 4 — Regarde : **POWERPOINT**

Consignes à répéter entre sessions.


## Leçon 3.2 — Comprendre CLAUDE.md

### Slide 5 — Regarde : **POWERPOINT + FICHIER**

Structure du fichier CLAUDE.md, repère `main.py` et `statistiques.py`.

**Dans le code :** ouvre `main.py` (point d’entrée) et `statistiques.py` (`calculer_moyenne`, `classer_etudiants`).

### Slide 6 — Regarde : **POWERPOINT**

Instructions ≠ contrôle de permissions ni tests.


## Leçon 3.3 — Créer et vérifier CLAUDE.md

### Slide 7 — Regarde : **TERMINAL / CLAUDE CODE**

Depuis la racine `gestion-etudiants`, `claude` puis `/init` ; relire le résultat.

**À exécuter dans le terminal Claude Code** : `/init` (si pris en charge). Le fichier peut être créé manuellement.

### Slide 8 — Regarde : **VS CODE**

Ouvrir `CLAUDE.md` et comparer les sections Architecture / Règles à la slide.

**Attention :** `CLAUDE.md` est **à créer** dans le ZIP étudiant ; un exemple complet existe uniquement dans la correction.

### Slide 9 — Regarde : **CLAUDE CODE**

Utiliser `/context`, puis demander les conventions ; vérifier leur restitution.


## Leçon 3.4 — Portée des instructions

### Slide 10 — Regarde : **POWERPOINT**

`~/.claude/CLAUDE.md` (utilisateur) vs `./CLAUDE.md` (projet).

### Slide 11 — Regarde : **POWERPOINT + VS CODE**

Comparer préférence générale et règles propres à `main.py`.


## Leçon 3.5 — Bien rédiger les instructions

### Slide 12 — Regarde : **POWERPOINT + TESTS**

Remplacer phrases vagues par règles vérifiables ; ouvrir `tests/test_statistiques.py`.

**Dans le code :** vérifie les exigences réelles dans `tests/test_statistiques.py` ; une règle « lancer les tests » est mesurable.

### Slide 13 — Regarde : **CLAUDE CODE**

Demander un audit de `CLAUDE.md` sans modification ; prompt fourni.

**Dans Claude Code :** copie le prompt exact depuis `05_PROMPTS/PROMPTS_MODULE_03.md`.


## Leçon 3.6 — LAB classement

### Slide 14 — Regarde : **POWERPOINT**

Présentation du lab ; préparer copie projet étudiant.

### Slide 15 — Regarde : **POWERPOINT**

Cinq étapes : règles, chargement, plan, implémentation, tests.

### Slide 16 — Regarde : **VS CODE**

Afficher `main.py`, `etudiants.py`, `statistiques.py` ; `classer_etudiants` est un TODO.

**Dans VS Code :** recherche `def classer_etudiants` dans `statistiques.py`. La fonction n’est pas encore implémentée : c’est normal. Regarde aussi `ETUDIANTS` dans `etudiants.py`.

### Slide 17 — Regarde : **CLAUDE CODE**

Saisir prompt de planification sans modification.

**Dans Claude Code :** demande un plan en lecture seule. La demande affichée en slide est reprise dans les prompts.

### Slide 18 — Regarde : **TERMINAL + TESTS**

Lancer unittest : note décroissante, égalité, vide, pas de mutation.

**Dans PowerShell :**
```powershell
python -m unittest discover -s tests -v
python main.py
```
**Résultat attendu après correction :** tous les tests réussissent, classement `18 → 15 → 15 → 12` ; égalités par nom puis identifiant ; liste vide acceptée.

### Slide 19 — Regarde : **POWERPOINT**

Synthèse contexte / CLAUDE.md / permissions / tests.

### Slide 20 — Regarde : **POWERPOINT**

Transition vers le module 4 : Skills.

## Où trouver les notions concrètes ?

| Notion mentionnée | Fichier à consulter | Ce qu’il faut chercher |
|---|---|---|
| Point d’entrée | `main.py` | `main()` et appel à `classer_etudiants` |
| Données | `etudiants.py` | `ETUDIANTS` et `afficher_etudiants` |
| Moyenne | `statistiques.py` | `calculer_moyenne` |
| Classement à créer | `statistiques.py` | `classer_etudiants`, `NotImplementedError` |
| Vérification des critères | `tests/test_statistiques.py` | `test_classement_*` |
| Conventions de l’agent | `CLAUDE.md` | À créer côté étudiant ; modèle côté formateur |
| Prompts à reproduire | `05_PROMPTS/PROMPTS_MODULE_03.md` | `/init`, `/context`, audit et plan |

## Travail à rendre

1. Un `CLAUDE.md` adapté au projet et dont tu peux expliquer les règles.
2. Une fonction `classer_etudiants` opérationnelle sans modifier la liste d’entrée.
3. La sortie de `python -m unittest discover -s tests -v`.
4. Un rapport bref indiquant ce que Claude Code a proposé, ce que tu as vérifié, et les limites de `CLAUDE.md`.

**Rappel :** utiliser Claude Code peut nécessiter un compte et une connexion. Les tests Python peuvent être exécutés sans connexion à Claude.
