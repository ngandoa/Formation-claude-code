# Module 8 — Guide étudiant fondé sur le projet d’origine

**TeachMeMore • Développer professionnellement avec Claude Code**  
**9 vidéos • 36 diapositives • projet `gestion-etudiants`**

> Ce document accompagne les vidéos **déjà enregistrées** : il n’est pas destiné au formateur pendant le tournage. Les renvois sont établis à partir du PowerPoint de 36 slides et des fichiers originaux étudiant/correction. Les minutages ne sont pas fournis, faute de vidéos finales. Si le PowerPoint affiché dans la vidéo est la version graphique alternative, les numéros restent 1 à 36 mais certains titres changent légèrement.

## Préparer son environnement

1. Décompresser `TeachMeMore_Module_08_Exercices_Etudiant.zip`, ouvrir le dossier `gestion-etudiants` dans VS Code.
2. Dans un terminal PowerShell, exécuter `python --version`, `git --version`, puis `python main.py`.
3. Lancer `python -m unittest discover -s tests -v` : la version de départ présente **3 échecs et 2 erreurs sur 10 tests**, ce qui est volontaire.
4. Ne pas utiliser directement la correction : conserver une copie vierge pour le laboratoire final.

**Convention de lecture :** `[SLIDE]` = observer l’explication ; `[CODE]` = rechercher le fichier/la fonction dans VS Code ; `[TERMINAL]` = reproduire la commande ; `[CLAUDE]` = saisir le prompt. Si la vidéo dit quelque chose qui n’apparaît pas sur le PowerPoint, ce guide indique le fichier à ouvrir.

**Attention à la version des fichiers :** `_source()` et `return dict(etudiant)` n’existent **pas au départ**. Ils apparaissent dans la **correction** ou après votre travail. Les tests sont des critères de comportement, pas des solutions déjà implémentées.

## Vidéo 8.1 — Workflow professionnel : analyser, planifier, modifier, vérifier

**Parcours écran :** POWERPOINT → VS CODE → CLAUDE CODE.  \n**Fichiers à ouvrir :** `main.py`, `donnees.py`, `services.py`, `tests/test_services.py`.

### Slide 01 — Le vrai cycle de travail

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 02 — Identifier les acteurs

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 03 — Ordre recommandé

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 04 — Mini-démonstration

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Observer les quatre étapes : comprendre, planifier, modifier, vérifier.

- Ouvrir `main.py` : `main()` appelle `statistiques()` importée de `services.py`.

- Dans `services.py`, relever les quatre fonctions publiques sans les modifier.

- Dans Claude Code, demander une cartographie en lecture seule et comparer les noms cités avec les fichiers présents.



**[CLAUDE] Prompt associé à la démonstration :**

```text
Cartographie ce projet sans modifier aucun fichier. Indique les points d’entrée, les fonctions publiques, les dépendances et les tests disponibles. Cite les fichiers concernés.
```

**Résultat à observer :** La cartographie mentionne `main.py`, `services.py`, `donnees.py` et les tests ; aucune modification n’est nécessaire.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.2 — Explorer une base de code existante

**Parcours écran :** POWERPOINT → VS CODE → CLAUDE CODE.  \n**Fichiers à ouvrir :** `main.py`, `donnees.py`, `services.py`, `tests/test_services.py`.

### Slide 05 — Lire un projet inconnu

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 06 — Questions à poser à Claude

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 07 — Repérer les risques

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 08 — Démonstration de lecture

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Suivre le chemin de données : `donnees.py` fournit `ETUDIANTS`, `services.py` transforme les données, `main.py` les affiche.

- Observer dans `services.py` la division `sum(...) / len(etudiants)` : que se passe-t-il si la liste est vide ?

- Repérer `classement()` qui trie uniquement sur `note` en ordre croissant ; le besoin attend un ordre décroissant puis un départage par nom.

- Lire les dix scénarios de `tests/test_services.py` avant de modifier le projet.



**[CLAUDE] Prompt associé à la démonstration :**

```text
Analyse le parcours des données de donnees.py vers main.py. Identifie les fonctions publiques, les cas limites et les risques. Cite les lignes concernées sans modifier de fichier.
```

**Résultat à observer :** Être capable d’expliquer l’origine des données, le flux et au moins trois risques concrets.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.3 — Planifier avant de modifier

**Parcours écran :** POWERPOINT → TESTS → CLAUDE CODE.  \n**Fichiers à ouvrir :** `CLAUDE.md`, `services.py`, `tests/test_services.py`.

### Slide 09 — Pourquoi un plan ?

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 10 — Plan Mode

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 11 — Définir les critères

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 12 — Prompt de planification

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Lire les contraintes de `CLAUDE.md` : noms publics conservés, aucune dépendance supplémentaire et tests obligatoires.

- Exécuter les tests pour disposer d’un état initial et noter précisément les échecs.

- Dans Claude Code, demander un plan **sans aucune modification** : fichiers, cause, comportement attendu, critères de vérification.

- Comparer le plan proposé avec les assertions réelles des tests ; ne pas accepter des changements hors sujet.


**Commande de contrôle :**

```powershell
python -m unittest discover -s tests -v
```


**[CLAUDE] Prompt associé à la démonstration :**

```text
Analyse les échecs de tests de ce projet. Propose un plan en étapes avec les fichiers concernés, les causes probables, les cas limites et les tests à relancer. Ne modifie aucun fichier.
```

**Résultat à observer :** Le plan couvre moyenne vide, tri, validation de l’identifiant et copies des dictionnaires, sans réécriture arbitraire.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.4 — Déboguer avec Claude Code

**Parcours écran :** POWERPOINT → TERMINAL → VS CODE.  \n**Fichiers à ouvrir :** `services.py : moyenne()`, `tests/test_services.py : test_moyenne_liste_vide`.

### Slide 13 — Reproduire une anomalie

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 14 — Lire la trace

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 15 — Corriger la cause

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 16 — Démonstration tests rouges

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Repérer dans `moyenne()` la division par `len(etudiants)` ; une liste vide provoque `ZeroDivisionError`.

- Lire la sortie réelle de `python -m unittest discover -s tests -v` avant de corriger.

- Dans `tests/test_services.py`, retrouver `test_moyenne_liste_vide` : le contrat attendu est `None`.

- Faire proposer par Claude Code un correctif limité à ce cas, puis vérifier le diff et relancer tous les tests.


**Commande de contrôle :**

```powershell
python -m unittest discover -s tests -v
```


**[CLAUDE] Prompt associé à la démonstration :**

```text
À partir de test_moyenne_liste_vide, explique pourquoi moyenne([]) échoue et propose le plus petit correctif qui retourne None. Préserve l’interface publique. Montre le diff avant modification.
```

**Résultat à observer :** Après correction ciblée, la division par zéro disparaît ; d’autres tests peuvent encore échouer tant que les autres défauts restent.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.5 — Refactoriser sans régression

**Parcours écran :** POWERPOINT → VS CODE → TESTS.  \n**Fichiers à ouvrir :** `services.py : _source(), rechercher_etudiant(), classement(), statistiques()`.

### Slide 17 — Refactoring vs correction

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 18 — Extraire les responsabilités

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 19 — Éviter les effets de bord

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 20 — Vérifier après refactoring

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Distinguer correction d’un comportement et refactoring interne.

- Dans la **correction**, `_source(etudiants)` centralise le choix des données et évite de répéter `if etudiants is None`.

- Comparer dans `rechercher_etudiant()` : la version étudiant retourne `etudiant` ; la correction retourne `dict(etudiant)`, donc une copie.

- Comparer `classement()` : la correction renvoie une liste de **copies** pour éviter que le code appelant modifie `ETUDIANTS`.


**Commande de contrôle :**

```powershell
python -m unittest discover -s tests -v
```


**[CLAUDE] Prompt associé à la démonstration :**

```text
Compare services.py de départ et les modifications proposées. Identifie les effets de bord, les répétitions et les éléments refactorisables. Conserve les fonctions publiques et vérifie les tests.
```

**Résultat à observer :** Les tests `test_recherche_retour_copie` et `test_classement_retour_copies` montrent si les données sources restent inchangées.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.6 — Écrire des tests unitaires utiles

**Parcours écran :** POWERPOINT → VS CODE → TERMINAL.  \n**Fichiers à ouvrir :** `tests/test_services.py`, `services.py`.

### Slide 21 — Ce qu’un test prouve

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 22 — Construire des cas limites

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 23 — Red → Green → Refactor

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 24 — Exécuter et expliquer

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Ouvrir `tests/test_services.py` et compter les **10 méthodes** qui commencent par `test_`.

- Pour chaque test, identifier l’entrée, l’action, l’assertion et le cas limite.

- Rechercher `test_identifiant_invalide`, qui attend `ValueError` pour `-1` et `True` : en Python, `bool` est une sous-classe de `int`, un point important pour la validation.

- Lancer les tests sur la correction : les 10 doivent passer ; sur le départ, certains échouent volontairement.


**Commande de contrôle :**

```powershell
python -m unittest discover -s tests -v
```


**[CLAUDE] Prompt associé à la démonstration :**

```text
Lis tests/test_services.py et classe les cas en nominal, limites, erreurs d’entrée et protection contre les effets de bord. N’ajoute aucun test redondant sans justification.
```

**Résultat à observer :** Les tests vérifient des comportements définis, mais ne garantissent pas l’absence de tous les bugs.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.7 — Git et collaboration

**Parcours écran :** POWERPOINT → POWERSHELL → DIFF.  \n**Fichiers à ouvrir :** `services.py`, `.gitignore`, `dépôt Git local`.

### Slide 25 — Git comme filet de sécurité

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 26 — Commandes clés

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 27 — Lire un diff propre

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 28 — Commits explicites

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Travailler sur une copie de projet : ne pas initialiser Git dans un dossier de correction partagé.

- Utiliser `git status` pour repérer les changements, puis `git diff -- services.py` pour examiner précisément les lignes modifiées.

- Avant de créer un commit, vérifier que les tests passent et qu’aucun fichier sensible n’a été ajouté.

- Ne créer un commit qu’après vérification humaine ; un `git diff` propre ne remplace pas les tests.



**[CLAUDE] Prompt associé à la démonstration :**

```text
Examine git diff -- services.py et signale toute modification superflue ou régression possible. Ne crée aucun commit avant ma validation.
```

**Résultat à observer :** L’étudiant sait expliquer la différence entre `git status`, `git diff`, `git add` et `git commit`.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.8 — Revue de code assistée par IA

**Parcours écran :** POWERPOINT → GIT DIFF → CLAUDE CODE.  \n**Fichiers à ouvrir :** `services.py`, `tests/test_services.py`, `diff Git`.

### Slide 29 — La revue de code

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 30 — Délégation ciblée

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 31 — Prompt de revue

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 32 — Valider les remarques

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Comparer la proposition IA avec la réalité du code et les assertions des tests.

- Demander un audit en lecture seule : exactitude, cas limites, effets de bord, tests manquants.

- Faire citer des fonctions et, si possible, les lignes du diff ; ne pas accepter une remarque non démontrée.

- Rejouer les tests avant et après toute modification finalement autorisée.



**[CLAUDE] Prompt associé à la démonstration :**

```text
Réalise une revue de code en lecture seule du diff Git. Classe tes remarques par gravité et pour chacune cite le fichier, le comportement problématique, une preuve et un test possible. Ne modifie aucun fichier.
```

**Résultat à observer :** La revue produit des remarques vérifiables, non une nouvelle réécriture automatique.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?


## Vidéo 8.9 — Laboratoire final : moderniser gestion-etudiants

**Parcours écran :** POWERPOINT → NOUVEAU DOSSIER ÉTUDIANT → TESTS.  \n**Fichiers à ouvrir :** `main.py`, `donnees.py`, `services.py`, `tests/test_services.py`, `CLAUDE.md`.

### Slide 33 — Mission étudiant

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 34 — Parcours imposé

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 35 — Critères de validation

**[SLIDE]** : consulte la diapositive pour suivre la notion. Les fichiers et manipulations associés sont détaillés juste après ; garde le projet ouvert à côté.

### Slide 36 — Bilan et transition

**[SLIDE → DÉMONSTRATION]** : consulte la diapositive pour suivre la notion. Passe ensuite au projet VS Code ou au terminal pour appliquer les repères ci-dessous.


**[CODE / TERMINAL] Repères concrets du projet :**

- Extraire à nouveau le ZIP **étudiant** dans un dossier vierge et initialiser Git si besoin.

- Faire cartographier le projet et rédiger un plan avant modification.

- Corriger les quatre thèmes : moyenne vide, tri/départage, identifiants invalides, copies défensives.

- Lancer les dix tests, contrôler `python main.py`, vérifier `git diff`, puis faire une revue et un commit.


**Commande de contrôle :**

```powershell
python -m unittest discover -s tests -v
```


**[CLAUDE] Prompt associé à la démonstration :**

```text
Mission : moderniser le projet gestion-etudiants selon CLAUDE.md. Commence par un plan sans modification. Ensuite, corrige les cas limites en préservant les fonctions publiques et vérifie les dix tests.
```

**Résultat à observer :** Les **10 tests passent**, la commande `python main.py` fonctionne et le diff reste limité aux corrections nécessaires.


**Question d’auto-vérification :** peux-tu désigner le fichier ou le test qui démontre le comportement décrit, et expliquer ce qui existe avant correction ?

## Repères de code exacts et différences entre départ et correction

| Fonction | Fichier de départ | Comportement attendu après correction | Preuve dans les tests |
|---|---|---|---|
| `moyenne()` | `services.py` : division par `len(etudiants)` | `None` sur `[]` | `test_moyenne_liste_vide` |
| `classement()` | Tri par note croissante | Note décroissante et nom alphabétique à égalité | `test_classement_descendant_et_egalite` |
| `rechercher_etudiant()` | Ne valide pas l’ID, renvoie l’objet d’origine | `ValueError` si ID invalide, copie du dictionnaire | `test_identifiant_invalide`, `test_recherche_retour_copie` |
| `classement()` | Retourne des références des dictionnaires originaux | Copies indépendantes des dictionnaires | `test_classement_retour_copies` |
| `statistiques()` | Utilise les autres services | Fonctionne sur `[]` avec moyenne `None` et classement `[]` | `test_statistiques_liste_vide` |
| `_source()` | N’existe pas au départ | Centralise les données sources | Refactoring visible dans la correction |

## Exécuter le laboratoire sur Windows

```powershell
# Ouvrir PowerShell dans gestion-etudiants
python main.py
python -m unittest discover -s tests -v
# Démarrer Claude Code si installé et connecté
claude
```

Pour le laboratoire Git, sur une **copie neuve** du dossier :

```powershell
git init
git add .
git commit -m "chore: état initial du lab module 8"
git switch -c fix/services-etudiants
# Après modifications
git status
git diff -- services.py
python -m unittest discover -s tests -v
```

Si Git demande un nom ou un e-mail, configurer localement votre identité (`git config user.name ...` et `git config user.email ...`). Aucun `git commit` final ne doit être effectué avant vérification humaine.

## Livrables attendus

- Un `services.py` corrigé et compréhensible.
- Les **10 tests** de `tests/test_services.py` réussis.
- L’application `main.py` exécutable.
- Un diff Git lisible et un résumé de l’analyse faite avec Claude Code.

> Le ZIP de correction est destiné à la vérification **après** le travail personnel. La présence de 10 tests verts n’est pas une garantie universelle de qualité : il faut aussi relire les changements.
