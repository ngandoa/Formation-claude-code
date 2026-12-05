# Module 05 — Guide étudiant de suivi des vidéos

**Sujet :** Sous-agents Claude Code · **26 slides** · **6 leçons + introduction**  
**Source :** PowerPoint, script et laboratoire du `TeachMeMore_Module_05_Kit_Complet.zip` d’origine.  
**Public :** étudiants qui suivent les vidéos **déjà enregistrées**. Ce document n’est pas un script de tournage.

## Mode d’emploi — où regarder ?

- **SUPPORT** : garde le PowerPoint sous les yeux : le schéma explique la notion.
- **VS CODE** : mets la vidéo en pause et ouvre le chemin exact dans la version **étudiante** de `gestion-etudiants`.
- **TERMINAL** : ouvre PowerShell dans `gestion-etudiants` et compare le résultat obtenu, sans le présupposer.
- **CLAUDE CODE** : suis la délégation dans Claude Code. Les réponses et l’interface peuvent varier.
- **SUPPORT + VS CODE** : compare la définition de la slide avec son implémentation dans le projet.

**Préparation :** extraire `02_EXERCICES_ETUDIANT`, ouvrir `gestion-etudiants` dans VS Code, vérifier `python --version`, puis utiliser un terminal PowerShell dans le dossier contenant `main.py`.

**Ne cherche pas `revue-python.md` et `tests-python.md` dans la version étudiant : ils n’y sont pas encore.** Tu les crées au cours des slides 12 à 14. La correction séparée les contient.

**Errata du support d’origine, slide 21 :** la slide indique « 4 tests, dont 2 en erreur ». L’exécution réelle du projet étudiant donne **4 tests : 1 ERROR (ZeroDivisionError) et 1 FAIL (ValueError non déclenchée)**, avec 2 tests réussis. Les deux tests problématiques sont volontaires. Cette précision ne nécessite pas de refaire la vidéo.

## Arborescence réelle du projet étudiant

```text
gestion-etudiants/
├── CLAUDE.md
├── etudiants.py
├── main.py
├── statistiques.py
├── tests/
│   └── test_statistiques.py
└── .claude/
    └── agents/
        └── README.md  # Les deux agents restent à créer
```

## Suivre les leçons, slide par slide

### 5.0 — Introduction


#### Slide 1 — Les sous-agents : idée générale

**À regarder : SUPPORT.** Lire le titre : spécialiser une mission et garder la validation dans la conversation principale.


#### Slide 2 — Objectifs du module

**À regarder : SUPPORT.** Repérer les trois objectifs : comprendre, configurer, pratiquer.


### 5.1 — Comprendre la délégation


#### Slide 3 — Conversation et sous-agent

**À regarder : SUPPORT.** Distinguer conversation principale et mission déléguée.


#### Slide 4 — Cycle de délégation

**À regarder : SUPPORT.** Suivre demande → Claude Code → sous-agent → synthèse.


#### Slide 5 — Quand déléguer ?

**À regarder : SUPPORT.** Comparer audit de nombreux fichiers et question ponctuelle.


### 5.2 — Comparer CLAUDE.md, Skill et sous-agent


#### Slide 6 — Trois rôles distincts

**À regarder : SUPPORT + PROJET.** Ouvrir CLAUDE.md : lire les règles générales. Le Skill audit-python est cité en rappel du module 4, mais n’est pas livré dans le projet étudiant du module 5.


#### Slide 7 — Exemple du projet

**À regarder : SUPPORT + PROJET.** Observer CLAUDE.md. Le sous-agent revue-python sera créé plus tard ; ne pas chercher un fichier déjà fourni.


#### Slide 8 — Sécurité par restriction des outils

**À regarder : SUPPORT.** Lire Read, Glob, Grep sur la diapo : la consigne « ne modifie rien » ne remplace pas une restriction d’outils.


### 5.3 — Anatomie d’un sous-agent


#### Slide 9 — Emplacement des agents

**À regarder : SUPPORT + VS CODE.** Ouvrir .claude/agents/README.md. Les deux fichiers .md mentionnés sur la slide sont encore absents du projet étudiant.


#### Slide 10 — Frontmatter YAML

**À regarder : SUPPORT + VS CODE.** Observer sur la diapo les champs name, description, tools et model. Ces lignes seront placées dans revue-python.md.


#### Slide 11 — Instructions sous le YAML

**À regarder : SUPPORT.** Repérer les cinq consignes du sous-agent revue-python, puis les recopier avec ses propres mots dans le fichier à créer.


### 5.4 — Construire les deux sous-agents


#### Slide 12 — Créer .claude/agents

**À regarder : TERMINAL + VS CODE.** Dans la racine gestion-etudiants, exécuter New-Item -ItemType Directory -Force .claude\agents. Le dossier existe déjà dans l’archive, mais les agents sont à créer.


#### Slide 13 — revue-python

**À regarder : VS CODE.** Créer .claude/agents/revue-python.md ; autoriser Read, Glob, Grep ; mission d’audit sans exécution ni modification.


#### Slide 14 — tests-python

**À regarder : VS CODE.** Créer .claude/agents/tests-python.md ; lire tests/test_statistiques.py ; analyser la couverture, sans lancer les tests depuis le sous-agent.


#### Slide 15 — Charger les agents

**À regarder : CLAUDE CODE.** Relancer Claude Code depuis la racine. Le support mentionne /agents : selon la version cette commande peut être absente. Demander une délégation explicite et vérifier son lancement, plutôt que conclure d’une simple liste.


### 5.5 — Délégation et analyse des rapports


#### Slide 16 — Déléguer revue-python

**À regarder : CLAUDE CODE.** Envoyer le prompt de revue-python présent dans PROMPTS_MODULE_05.md. Vérifier qu’aucun fichier n’est changé.


#### Slide 17 — Lire les constats et preuves

**À regarder : VS CODE + CLAUDE CODE.** Ouvrir statistiques.py lignes 1 à 3 pour inspecter le calcul de moyenne sur [] ; vérifier le rapport de l’agent contre le code.


**Ligne à retrouver dans `statistiques.py` :**

```python
return sum(notes) / len(notes)
```

Une liste vide fait échouer la division. Le test attend pourtant `ValueError` ; l’erreur effectivement levée est `ZeroDivisionError`.


#### Slide 18 — Déléguer tests-python

**À regarder : CLAUDE CODE + VS CODE.** Ouvrir tests/test_statistiques.py et demander une analyse des cas couverts, non l’exécution.


**Tests à retrouver :** `test_trois_etudiants`, `test_un_etudiant`, `test_liste_vide`, `test_note_invalide`. Ces quatre méthodes sont présentes dans `tests/test_statistiques.py`.


#### Slide 19 — Deux rapports, un plan

**À regarder : CLAUDE CODE.** Comparer constat du code et analyse des tests. Demander un plan sans modification ; valider ensuite dans la conversation principale.


### 5.6 — Lab final et synthèse


#### Slide 20 — Mission complète

**À regarder : SUPPORT + PROJET.** Reprendre ENONCE_LAB.md et vérifier la présence du dossier gestion-etudiants.


#### Slide 21 — Exécuter les tests initiaux

**À regarder : TERMINAL.** Dans gestion-etudiants : python main.py puis python -m unittest discover -s tests -v. Résultat réel : 4 tests, 1 ERROR + 1 FAIL (voir note d’errata).


```powershell
python main.py
python -m unittest discover -s tests -v
```

**Résultat du projet original testé :** 2 OK, 1 ERROR, 1 FAIL. Voir `ERRATA_ET_VERIFICATIONS.md`.


#### Slide 22 — Missions des deux agents

**À regarder : CLAUDE CODE + VS CODE.** Le code à auditer est statistiques.py ; les critères de tests sont dans tests/test_statistiques.py.


#### Slide 23 — Corriger après validation

**À regarder : CLAUDE CODE + TERMINAL.** Après validation du plan, modifier statistiques.py depuis la session principale ; relancer les quatre tests puis lire le diff.


```powershell
python -m unittest discover -s tests -v
```

**Objectif de la correction :** 4 tests sur 4 réussissent. La sortie réelle doit être vérifiée par l’étudiant.


#### Slide 24 — Débrief

**À regarder : SUPPORT + RAPPORT.** Vérifier que les fichiers d’agents sont distincts et que le rapport mentionne preuves et recommandations.


#### Slide 25 — Synthèse

**À regarder : SUPPORT.** Récapituler créer → déléguer → comparer → vérifier ; expliquer pourquoi la restriction des outils compte.


#### Slide 26 — Transition Hooks

**À regarder : SUPPORT.** Le module 6 présente les contrôles automatiques. Ne pas mélanger Hooks et sous-agents pendant ce lab.

## Exercices à réaliser

**Exercice 1 — Lecture du projet.** Repère `main.py`, `etudiants.py`, `statistiques.py` et explique ce que calcule la fonction `calculer_moyenne`.

**Exercice 2 — Audit du code.** Crée `.claude/agents/revue-python.md` en utilisant le YAML présenté sur la slide 10. Vérifie que le sous-agent ne dispose que de `Read, Glob, Grep`. Demande un rapport avec chemins, preuves, gravités et recommandations.

**Exercice 3 — Audit des tests.** Crée `.claude/agents/tests-python.md`, analyse les quatre tests existants sans les exécuter depuis le sous-agent, puis propose au moins deux cas supplémentaires.

**Exercice 4 — Deux délégations.** Dans Claude Code, invoque explicitement chacun des agents. Compare les deux rapports et vérifie que le code n’a pas été modifié.

**Exercice 5 — Correction contrôlée.** Fais approuver un plan dans la conversation principale. Corrige `statistiques.py` pour traiter une liste vide et refuser les notes hors de l’intervalle 0–20. Relance les tests.

**Exercice 6 — Livrable.** Rédige un bref compte-rendu : anomalies confirmées, outils autorisés, modifications appliquées, résultats des tests et limites des analyses.

## Critères d’autoévaluation

- [ ] Je sais distinguer `CLAUDE.md`, Skill et sous-agent.
- [ ] Je sais créer deux agents Markdown à frontmatter YAML.
- [ ] Je sais expliquer les restrictions `Read, Glob, Grep`.
- [ ] Je sais relier chaque constat à `statistiques.py` ou à un test réel.
- [ ] Je ne confonds pas détection, correction et validation.
- [ ] J’ai relancé les tests après correction et obtenu **4 OK**.

## Sources et limites

Guide élaboré en lisant **le PowerPoint original**, **le script de narration original**, **l’énoncé du lab**, **le projet étudiant** et **la correction**. Les deux archives Python sont inchangées. Ce guide n’a pas été minuté sur les enregistrements vidéo et ne garantit pas que ta version locale de Claude Code offre la même interface que la vidéo.
