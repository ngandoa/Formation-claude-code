# TEACHMEMORE — MODULE 5 — SCRIPT INTÉGRAL À LIRE

## Guide de lecture
**À DIRE** = phrase à prononcer. **ACTION / COMMANDE / PROMPT** = manipulation à faire, non à lire. Les réponses des agents varient ; n’annonce jamais une réussite non observée.

## Introduction générale
**À DIRE**
Bienvenue dans ce cinquième module de notre formation Claude Code. Dans les modules précédents, nous avons appris à explorer un projet, à conserver des règles dans CLAUDE.md et à définir des procédures réutilisables avec les Skills. Aujourd'hui, nous allons apprendre à créer des assistants spécialisés : les sous-agents. Nous allons comprendre leur intérêt, leur structure, leurs permissions et leur fonctionnement, puis construire deux agents sur notre projet de gestion des étudiants. À la fin, vous serez capables de déléguer une analyse de code et une étude des tests tout en conservant le contrôle des modifications. Commençons par comprendre ce qu'est un sous-agent.

## Leçon 5.1 — Comprendre les sous-agents
**Support : Slide 3–5**

### SLIDE 3 — Concept
**À DIRE**
Bienvenue dans le module cinq de notre formation Claude Code. Jusqu'ici, nous avons appris à dialoguer avec Claude Code, à lui transmettre des instructions durables avec CLAUDE.md et à créer des procédures spécialisées avec les Skills. Nous allons maintenant franchir une nouvelle étape : les sous-agents.

Un sous-agent est un assistant spécialisé auquel Claude Code peut confier une tâche particulière. Imaginez que nous travaillions sur une application Python et que nous souhaitions analyser la qualité du code. Plutôt que de mélanger toutes les recherches et toutes les analyses dans notre conversation principale, nous pouvons confier ce travail à un agent de revue de code.

Cet agent dispose de son propre contexte de travail. Il explore les fichiers utiles, prépare son analyse, puis transmet son résultat à la conversation principale. L'intérêt est double : nous spécialisons la mission, et nous évitons de remplir inutilement notre conversation avec tous les détails intermédiaires.

### SLIDE 4 — Schéma de délégation
**À DIRE**
Regardez ce schéma. En haut, nous retrouvons l'utilisateur et la conversation principale. À partir d'une demande, Claude Code peut déléguer une recherche à un sous-agent. Ce dernier effectue sa tâche dans un contexte distinct, puis renvoie une synthèse.

Attention à une nuance importante : un sous-agent ne signifie pas nécessairement une intelligence artificielle différente ni une autorisation illimitée. C'est une configuration de travail spécialisée, qui peut définir ses propres instructions, son modèle et ses outils. Le lancement d'un sous-agent consomme aussi des ressources et compte dans les limites d'utilisation de Claude Code.

### SLIDE 5 — Pourquoi déléguer
**À DIRE**
Prenons un exemple concret. Je souhaite qu'un agent examine les erreurs potentielles dans mes fichiers Python, tandis que la conversation principale reste concentrée sur l'objectif global. C'est un bon cas d'usage. En revanche, pour poser une question très simple sur une ligne de code, créer un sous-agent peut être inutile.

Retenez cette première idée : nous utilisons les sous-agents pour des tâches spécialisées, répétées ou suffisamment importantes pour justifier un travail séparé. Dans la prochaine leçon, nous allons comparer les sous-agents aux Skills et au fichier CLAUDE.md.

### Démonstrations à préparer avant de filmer
**ACTION :**
```text
Afficher un projet et expliquer le schéma de délégation.
```

## Leçon 5.2 — CLAUDE.md, Skills et sous-agents : qui fait quoi ?
**Support : Slide 6–8**

### SLIDE 6 — Trois fonctions différentes
**À DIRE**
Dans le module trois, nous avons créé un fichier CLAUDE.md. Son rôle est de préciser les conventions générales de notre projet, par exemple le langage utilisé, les règles de développement et la façon d'exécuter les tests.

Dans le module quatre, nous avons créé un Skill d'audit Python. Un Skill décrit une procédure réutilisable, par exemple les étapes à suivre pour examiner un dépôt et produire un rapport.

Aujourd'hui, nous créons un sous-agent. Celui-ci joue le rôle d'un intervenant spécialisé, capable d'exécuter une mission dans son propre contexte. Les trois mécanismes sont donc complémentaires, mais ils n'ont pas exactement le même rôle.

### SLIDE 7 — Exemple concret
**À DIRE**
Reprenons notre application de gestion des étudiants. CLAUDE.md peut demander de respecter PEP 8 et de ne pas ajouter de dépendances sans justification. Notre Skill audit-python peut définir la méthode d'audit. Et notre sous-agent revue-python peut effectuer l'analyse du code, avec des outils de lecture, sans disposer d'outils de modification.

Nous pouvons également créer un second sous-agent dédié aux tests. Il cherchera les scénarios non couverts et présentera une liste de tests recommandés. Ce partage du travail permet d'obtenir deux regards complémentaires.

### SLIDE 8 — Points de vigilance
**À DIRE**
Je veux souligner un principe : une instruction écrite dans un fichier ne garantit jamais à elle seule la sécurité du système. Lorsque nous voulons empêcher un agent de modifier des fichiers, nous devons aussi limiter les outils qu'il peut utiliser.

Nous allons donc commencer avec des sous-agents de lecture seule. Notre objectif sera d'analyser, de comparer et de proposer des améliorations, sans modifier automatiquement notre application. C'est une bonne pratique pour découvrir la délégation avant de passer aux scénarios plus avancés.

### Démonstrations à préparer avant de filmer
**ACTION :**
```text
Afficher CLAUDE.md, le Skill audit-python du module 4, puis annoncer les nouveaux agents.
```

## Leçon 5.3 — Comprendre la structure d’un sous-agent
**Support : Slide 9–11**

### SLIDE 9 — Emplacement
**À DIRE**
Un sous-agent personnalisé peut être défini dans un simple fichier Markdown. Pour notre projet, nous allons le placer dans le dossier point claude, puis agents. Le chemin complet sera point claude, barre oblique agents, barre oblique revue-python point md.

Ce dossier est spécifique au projet. Il est différent du dossier personnel, dans lequel nous pourrions conserver des agents accessibles depuis plusieurs projets. Nous allons commencer par le niveau projet pour bien maîtriser notre exemple.

### SLIDE 10 — En-tête YAML
**À DIRE**
Ouvrons maintenant le fichier. Nous commençons par trois tirets : c'est le début de l'en-tête YAML. Nous renseignons le nom de l'agent, une description claire, les outils autorisés et éventuellement le modèle. Puis nous fermons l'en-tête avec trois tirets.

Le nom sert à identifier l'agent. La description explique à Claude Code quand il faut lui déléguer une tâche. Cette description doit être précise, car elle aide l'outil à sélectionner le bon spécialiste. Le champ tools nous permet de limiter les capacités. Dans notre exemple, nous choisissons uniquement Read, Glob et Grep.

### SLIDE 11 — Instructions de mission
**À DIRE**
Après l'en-tête, nous écrivons les instructions métier de notre sous-agent. Nous lui demandons d'analyser les fichiers Python, de citer les chemins concernés, de distinguer les anomalies confirmées des hypothèses et de produire un rapport structuré.

Nous indiquons explicitement qu'il ne doit effectuer aucune modification. Mais surtout, nous ne lui attribuons pas les outils permettant d'écrire ou d'exécuter des commandes. Dans une configuration restrictive comme celle-ci, le sous-agent se concentre donc sur la lecture et l'analyse. Passons maintenant à la création des deux agents.

### Démonstrations à préparer avant de filmer
**POWERSHELL :**
```text
New-Item -ItemType Directory -Force .claude\agents
```

**ACTION :**
```text
Ouvrir revue-python.md et expliquer YAML : name, description, tools, model.
```

## Leçon 5.4 — Créer deux sous-agents pour notre projet Python
**Support : Slide 12–15**

### SLIDE 12 — Préparer le dossier
**À DIRE**
Nous allons maintenant travailler directement sur notre projet gestion-etudiants. Je commence par afficher les fichiers dans Visual Studio Code. Nous retrouvons main.py, etudiants.py, statistiques.py, le dossier tests et notre fichier CLAUDE.md.

Je crée ensuite un dossier .claude, puis un sous-dossier agents. C'est ici que nous allons stocker les définitions. Notre premier agent s'appelle revue-python. Son rôle est de réaliser une revue de code en lecture seule.

### SLIDE 13 — Créer revue-python
**À DIRE**
J'ouvre le fichier revue-python.md. Dans l'en-tête YAML, je renseigne name, description, tools et model. Je choisis Read, Glob et Grep : le sous-agent pourra lire les fichiers et chercher du code, mais ne recevra pas les outils Write, Edit ou Bash.

Ensuite, j'écris ses consignes : analyser la lisibilité, les erreurs possibles et les cas limites. Je lui demande de préciser pour chaque constat le fichier concerné, la gravité, les preuves et les recommandations. Je termine en exigeant qu'il sépare clairement les problèmes observés des points à vérifier.

### SLIDE 14 — Créer tests-python
**À DIRE**
Créons maintenant un deuxième agent, tests-python. Celui-ci ne va pas exécuter les tests : son rôle est d'examiner les tests existants et de rechercher les cas manquants. Nous utiliserons à nouveau uniquement des outils de lecture.

Pourquoi distinguer ces rôles ? Parce qu'une revue de code ne répond pas exactement aux mêmes questions qu'une analyse de couverture fonctionnelle. Nous disposons maintenant de deux spécialistes dont les rapports peuvent se compléter.

### SLIDE 15 — Vérification
**À DIRE**
Je vais enregistrer les deux fichiers, puis lancer Claude Code depuis la racine du projet. Nous pouvons demander à Claude quels sous-agents sont disponibles et, si nécessaire, examiner la commande /agents sur notre version.

Si un agent n'apparaît pas, je commence par vérifier l'emplacement du fichier, le nom, la description et la présence des deux délimiteurs YAML. Je peux aussi relancer la session pour exclure un problème de chargement. Maintenant que les agents sont créés, nous allons apprendre à leur confier une mission.

### Démonstrations à préparer avant de filmer
**ACTION :**
```text
Créer les deux fichiers à partir des modèles fournis dans CORRECTION_FORMATEUR.
```

**PROMPT :**
```text
Quels sous-agents personnalisés sont disponibles dans ce projet ? Donne uniquement leurs noms et rôles.
```

**COMMANDE :**
```text
/agents
```

## Leçon 5.5 — Déléguer une tâche et interpréter les résultats
**Support : Slide 16–19**

### SLIDE 16 — Délégation explicite
**À DIRE**
Pour notre première démonstration, je ne vais pas attendre que Claude Code choisisse lui-même un sous-agent. Je vais explicitement demander : utilise le sous-agent revue-python pour examiner le projet, sans modifier les fichiers.

Cela permet de montrer précisément ce que signifie la délégation. Dans l'interface, je recherche la ligne ou l'indication correspondant à l'exécution de notre sous-agent. Selon la version de Claude Code, l'affichage peut être légèrement différent.

### SLIDE 17 — Résultat du premier agent
**À DIRE**
Le sous-agent effectue son analyse dans un contexte distinct, puis retourne une synthèse. Nous lisons maintenant ses conclusions. L'objectif n'est pas de considérer automatiquement son rapport comme exact. Nous allons vérifier qu'il cite les bons fichiers et qu'il identifie les véritables risques présents dans notre application.

Notre projet comporte notamment un calcul de moyenne qui doit être examiné lorsque la liste est vide. Le sous-agent peut également signaler des contrôles de saisie manquants. Nous vérifierons les constats en regardant le code source.

### SLIDE 18 — Deuxième délégation
**À DIRE**
Demandons maintenant à Claude Code d'utiliser tests-python. Je veux connaître les tests présents, les cas non couverts et les scénarios à ajouter. Cet agent doit rester en lecture seule : il propose des tests, mais ne les exécute pas dans cette configuration.

Nous pouvons maintenant comparer les résultats des deux spécialistes. L'un est centré sur la qualité du code, l'autre sur la couverture des tests. C'est la valeur de la spécialisation.

### SLIDE 19 — Décision humaine
**À DIRE**
Les sous-agents ont maintenant terminé leur travail. Il nous appartient de décider quelles recommandations suivre. Nous pouvons demander à la conversation principale de réunir les constats, de prioriser les problèmes et de préparer un plan de correction.

Mais une recommandation n'est pas une preuve. Nous devons confirmer les problèmes, puis tester les corrections avant de déclarer la tâche terminée. Nous allons appliquer cette méthode dans notre laboratoire final.

### Démonstrations à préparer avant de filmer
**PROMPT :**
```text
Utilise explicitement le sous-agent revue-python pour auditer les fichiers Python de ce projet. Ne modifie aucun fichier. Présente les constats avec chemins et preuves.
```

**PROMPT :**
```text
Utilise explicitement le sous-agent tests-python pour analyser les tests existants, identifier les scénarios manquants et proposer des cas de test. Ne modifie rien et ne lance aucune commande.
```

**PROMPT :**
```text
Rassemble les deux rapports, classe les problèmes confirmés par priorité et propose un plan de correction. Ne modifie aucun fichier.
```

## Leçon 5.6 — LAB final : audit et correction contrôlée
**Support : Slide 20–24**

### SLIDE 20 — Mission
**À DIRE**
Bienvenue dans le laboratoire final du module cinq. Vous allez recevoir une application Python de gestion des étudiants. Notre objectif n'est pas simplement de corriger un bug, mais d'organiser notre travail avec plusieurs sous-agents spécialisés.

Première mission : vérifier que les fichiers revue-python.md et tests-python.md sont correctement définis. Deuxième mission : déléguer une revue de code et une analyse des tests. Troisième mission : examiner leurs rapports. Enfin, nous demanderons à Claude Code de préparer une correction contrôlée.

### SLIDE 21 — Exécution initiale
**À DIRE**
Je commence par lancer le programme Python et les tests fournis. Nous relevons les résultats sans rien modifier. Dans ce lab, des cas limites sont volontairement mal gérés. Ce point est important : pour savoir si nous avons amélioré un projet, il faut connaître son état initial.

Je lance ensuite Claude Code depuis la racine du dossier. Les deux agents sont disponibles pour les tâches que nous allons leur confier.

### SLIDE 22 — Double analyse
**À DIRE**
Je demande à revue-python d'examiner le projet et de produire un rapport avec les problèmes vérifiables. Puis je demande à tests-python d'évaluer les tests et d'identifier les scénarios manquants. Nous comparons leurs conclusions.

Le premier doit remarquer le risque de division par zéro dans le calcul de moyenne. Le second doit vérifier si les tests couvrent bien une liste vide et les notes invalides. L'important est de ne pas inventer de résultat : nous commentons ce que Claude Code affiche réellement.

### SLIDE 23 — Correction et validation
**À DIRE**
Nous allons maintenant demander à Claude Code, dans la conversation principale et après avoir examiné un plan, de corriger les défauts confirmés. Il est essentiel de préciser que nos deux sous-agents de revue restent en lecture seule. La correction est une étape distincte, réalisée sous notre contrôle.

Une fois les modifications effectuées, nous exécutons les tests. Nous vérifions que le cas de liste vide est traité et que les notes invalides sont refusées. Ensuite, nous relisons les changements avant de conclure.

### SLIDE 24 — Débrief
**À DIRE**
Nous venons de mener un travail complet en séparant les responsabilités. Un sous-agent a relu le code ; un deuxième a analysé les tests ; la conversation principale a préparé la correction et nous avons réalisé la validation.

Le message essentiel de ce module est simple : déléguer ne veut pas dire renoncer à contrôler. Nous utilisons les sous-agents pour mieux organiser le travail, limiter les outils et rendre les analyses plus ciblées. Dans le module suivant, nous découvrirons les Hooks, qui permettent de déclencher des contrôles automatiquement à certains moments du workflow.

### Démonstrations à préparer avant de filmer
**POWERSHELL :**
```text
python main.py
```

**POWERSHELL :**
```text
python -m unittest discover -s tests -v
```

**PROMPT :**
```text
Utilise revue-python puis tests-python pour examiner ce lab. Conserve les deux analyses distinctes et cite les fichiers concernés. Ne modifie rien.
```

**PROMPT :**
```text
À partir des deux rapports, prépare un plan de correction pour gérer les listes vides et rejeter les notes hors de 0 à 20. Ne modifie rien pour le moment.
```

**PROMPT :**
```text
Le plan est validé. Applique seulement les corrections nécessaires dans la conversation principale, ajoute ou ajuste les tests, puis exécute les tests. Présente les modifications et les résultats réels.
```

## Conclusion du module
**À DIRE**
Nous voici à la fin de ce module consacré aux sous-agents Claude Code. Vous savez désormais distinguer un fichier CLAUDE.md, un Skill et un sous-agent. Vous avez découvert comment créer un agent avec un fichier Markdown et un en-tête YAML, limiter ses outils, déclencher une délégation et interpréter le résultat. Nous avons également construit deux agents spécialisés, l'un pour la revue de code et l'autre pour l'analyse des tests, avant de les utiliser sur notre projet Python. Le point le plus important à retenir est que la spécialisation ne supprime ni le besoin de vérification ni la responsabilité de l'utilisateur. Dans le module suivant, nous découvrirons les Hooks pour automatiser certains contrôles au bon moment. À tout de suite.

## Validation avant enregistrement
- Vérifier la création des agents et la délégation réelle dans ta version Claude Code.
- Montrer les tests initiaux qui échouent, puis les tests corrigés qui passent.
- Masquer les identifiants et toute information privée.
- Ne pas lire à voix haute les blocs ACTION et PROMPT.

## Source technique
Documentation officielle : https://code.claude.com/docs/en/sub-agents (consultée le 25/11/2026).