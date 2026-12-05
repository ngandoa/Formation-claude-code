# Claude Code de ZÉRO à EXPERT 🚀

### Agents IA · Skills · Hooks · MCP · Développement Python · DevOps · Automatisation

**Formation pratique TeachMeMore — par Armel NGANDO**

Bienvenue dans l'espace de ressources de la formation **Claude Code de ZÉRO à EXPERT**. Ce dépôt accompagne les vidéos du cours et rassemble les éléments nécessaires pour **comprendre, reproduire et vérifier les démonstrations** : supports, projets d'exercices, guides de suivi et, lorsqu'elles sont publiées, corrections.

> **Commencez ici :** récupérez le dépôt une fois, ouvrez le dossier du module suivi dans la vidéo, puis travaillez sur la **version étudiant** du projet. Les différents modules peuvent contenir des projets indépendants : ne supposez pas qu'un fichier modifié au module 2 doit être réutilisé au module 3.

**Dépôt officiel :** https://github.com/ngandoa/Formation-claude-code  
**Plateforme de formation :** https://teachmemore.fr/  
**Documentation officielle Claude Code :** https://code.claude.com/docs/en/quickstart

---

## 1. Comment récupérer les ressources du cours ?

Deux possibilités :

### Option A — Cloner le dépôt GitHub (recommandé)

Ouvrez **PowerShell**, Windows Terminal ou le terminal de VS Code :

```powershell
git --version
git clone https://github.com/ngandoa/Formation-claude-code.git
cd Formation-claude-code
code .
```

Cette opération crée un dossier local `Formation-claude-code` contenant les ressources du dépôt. La commande `code .` ouvre ce dossier dans VS Code, si la commande `code` est disponible.

**Le clonage est à faire une seule fois.** Pour récupérer les nouvelles ressources publiées ensuite :

```powershell
cd Formation-claude-code
git pull --ff-only
```

> Avant de mettre à jour le dépôt, **sauvegardez vos modifications d'exercice dans un dossier de travail distinct**. Une mise à jour Git n'est pas destinée à écraser votre travail personnel.

### Option B — Télécharger sans Git

1. Ouvrez [le dépôt GitHub](https://github.com/ngandoa/Formation-claude-code).
2. Cliquez sur **Code**, puis **Download ZIP**.
3. Décompressez l'archive dans un dossier de votre choix.
4. Ouvrez ce dossier dans VS Code.

Le téléchargement ZIP est une photographie du dépôt au moment du téléchargement : pour recevoir de nouvelles ressources, téléchargez de nouveau le ZIP.

**Pour un seul module :** vous pouvez aussi ouvrir le dossier correspondant directement sur GitHub et consulter ou télécharger ses fichiers. GitHub ne propose pas toujours un bouton natif de téléchargement de dossier entier ; le clonage reste la méthode la plus simple pour tout récupérer.

---

## 2. Parcours de la formation

Les noms de dossiers ci-dessous correspondent aux **dossiers de premier niveau constatés dans le dépôt GitHub**. Ouvrez celui de la leçon suivie.

| Module | Sujet | Ce que vous allez apprendre | Ressources pratiques principales |
|---|---|---|---|
| **01** | [Découverte / installation](./Module%201%20%E2%80%94%20Installation/) | Comprendre Claude Code, ses usages et le premier diagnostic d'un programme | Premier exemple Python : calcul de TVA / TTC |
| **02** | [Prise en main](./Module%202%20%E2%80%94%20Prise%20en%20main/) | Démarrer une session, poser des questions, explorer des fichiers, comprendre permissions et contexte | Application Python et moyenne de notes |
| **03** | [CLAUDE.md](./Module%203%20%E2%80%94%20CLAUDE.md/) | Donner des instructions durables à un projet et les vérifier | Gestion d'étudiants, classement des notes |
| **04** | [Skills](./Module%204%20%E2%80%94%20Skills/) | Écrire un Skill, décrire une procédure réutilisable et mener un audit | `.claude/skills/audit-python/SKILL.md` |
| **05** | [Sous-agents](./Module%205%20%E2%80%94%20Sous-agents/) | Déléguer une revue de code et une analyse de tests à des agents spécialisés | `revue-python` et `tests-python` |
| **06** | [Hooks](./Module%206%20%E2%80%94%20Hooks/) | Exécuter des contrôles avant et après les actions de Claude Code | Protection des fichiers et journalisation |
| **07** | [MCP](./Module%207%20%E2%80%94%20MCP/) | Connecter Claude Code à des outils, ressources et prompts d'un serveur Python | Serveur MCP de gestion d'étudiants |
| **08** | [Développement](./Module%208%20%E2%80%94%20D%C3%A9veloppement/) | Auditer, déboguer, refactoriser, tester et examiner les modifications | Application `gestion-etudiants` et tests unitaires |
| **09** | [DevOps](./Module%209%20%E2%80%94%20DevOps/) | Auditer Docker, Compose, CI/CD et Ansible avec l'aide de Claude Code | `Dockerfile`, `compose.yaml`, GitHub Actions, Ansible |
| **10** | [Automatisation](./Module%2010%20%E2%80%94%20Automatisation/) | Utiliser `claude -p`, les sorties JSON, la validation et l'orchestration Python | Audit automatisé, `validator.py`, `schema.json`, fixtures |

**Module 11 — Projet final : assistant IA DevOps.** Ce module est prévu dans le parcours pédagogique, mais **son dossier n'apparaît pas encore dans la racine du dépôt consulté le 5 décembre 2026**. Vérifiez le dépôt ou les ressources de votre plateforme de cours pour sa mise à disposition.

> **À savoir :** les noms des répertoires sont confirmés ; les sous-dossiers et archives peuvent évoluer avec les mises à jour du dépôt. Les exemples de fichiers et projets dans le tableau décrivent les laboratoires préparés pour la formation, **pas une garantie que tous ces fichiers sont déjà publiés dans chaque dossier GitHub**.

---

## 3. Que trouverez-vous dans un module ?

Selon le module et l'état de publication, vous pourrez trouver :

| Ressource | Utilité |
|---|---|
| **Support PowerPoint (`.pptx`)** | Retrouver les définitions, schémas et étapes présentés dans la vidéo |
| **Guide étudiant (`.md`)** | Savoir quelle diapositive, quel fichier, quelle fonction ou quelle commande consulter |
| **Projet de départ / exercices (`.zip`, `.py`, `.json`, etc.)** | Réaliser les manipulations sans regarder directement la solution |
| **Prompts et commandes (`.md`)** | Reproduire les requêtes montrées ou conseillées pendant la leçon |
| **Tests (`tests/`)** | Vérifier objectivement ce que votre code fait |
| **Correction / solution** | Comparer votre travail après avoir tenté l'exercice, si la correction est disponible |

**Important :** certains projets de départ contiennent des erreurs ou des fonctions non terminées **volontairement**. Un test en échec ne signifie pas toujours que l'archive est défectueuse : le laboratoire peut précisément consister à le faire réussir.

**Les guides sont des compagnons de vidéos déjà enregistrées** : ils renvoient aux diapositives et aux fichiers, mais ne garantissent pas des minutages exacts.

---

## 4. La bonne méthode pour suivre chaque vidéo

### Pendant la leçon : quel écran regarder ?

| Lorsque le formateur parle de… | Ce que vous devez regarder |
|---|---|
| Une notion, une architecture, un schéma | **PowerPoint / vidéo** : comprenez l'idée générale |
| Une fonction Python ou un fichier (`services.py`, `server.py`…) | **VS Code** : ouvrez le fichier indiqué dans le guide et retrouvez la fonction |
| Une configuration (`Dockerfile`, `settings.json`, `compose.yaml`…) | **VS Code** : observez les lignes concernées et leur rôle |
| Une commande (`python`, `git`, `docker`, `claude`…) | **Terminal** : observez d'abord, puis reproduisez-la dans le bon dossier |
| Un prompt, un Skill, un sous-agent | **Claude Code** : retrouvez l'instruction et l'effet obtenu |
| Un résultat de test ou un rapport JSON | **Terminal + fichier de sortie** : vérifiez ce que le programme a réellement produit |

**Exemple — Module 8 :** quand la vidéo explique qu'un retour `return etudiant` peut exposer le dictionnaire original, ouvrez `services.py`. Comparez cette instruction à `return dict(etudiant)` dans la correction : la seconde renvoie une copie superficielle. Vous n'êtes pas censé voir cette correction dès le début du laboratoire.

**Exemple — Module 10 :** si la vidéo parle du *validateur*, ouvrez `schema.json` (format attendu), `fixtures/claude_valid.json` (réponse d'exemple correcte), `fixtures/claude_invalid.json` (réponse d'exemple erronée) et `validator.py` (contrôle). Le validateur vérifie le contrat des données ; **il ne prouve pas à lui seul l'exactitude de l'analyse de l'IA**.

### Après la leçon : pratiquez puis vérifiez

1. Ouvrez le **guide étudiant** et identifiez les fichiers de la leçon.
2. Travaillez dans une **copie du projet étudiant**, jamais directement dans la correction.
3. Reproduisez les commandes ou prompts de la démonstration.
4. Exécutez les tests ou contrôles prévus.
5. Comparez au résultat attendu, puis consultez la correction **après votre tentative**.
6. Si un résultat diffère de la vidéo, vérifiez les versions des outils et les messages affichés avant de conclure.

---

## 5. Préparer son environnement

Le nécessaire varie selon le module ; **il n'est pas indispensable d'installer Docker, Ansible et le SDK MCP dès le module 1**.

### Outils de base

- **Git** pour cloner et mettre à jour les ressources : https://git-scm.com/downloads
- **VS Code** (ou un éditeur équivalent) : https://code.visualstudio.com/
- **Python 3** pour les labs Python : https://www.python.org/downloads/
- **Claude Code** et un moyen d'authentification compatible : https://code.claude.com/docs/en/quickstart
- **PowerShell / terminal** pour les exemples en ligne de commande.

Vérification sous PowerShell :

```powershell
git --version
python --version
claude --version
```

L'accès à Claude Code suppose un compte/abonnement ou un accès API compatible ; consultez les conditions et éventuels coûts sur la documentation officielle. L'utilisation de Python pour les tests locaux ne nécessite pas, en elle-même, de faire un appel à Claude.

### Installer Claude Code sous Windows (si nécessaire)

Reportez-vous toujours à la [documentation officielle](https://code.claude.com/docs/en/setup). La commande Windows PowerShell actuellement documentée est :

```powershell
irm https://claude.ai/install.ps1 | iex
```

Exécutez cette commande **uniquement après avoir vérifié que la source est bien officielle**. Puis ouvrez un nouveau terminal et vérifiez :

```powershell
claude --version
```

Vous pourrez ensuite lancer Claude Code **depuis le dossier du projet de votre exercice**, et non par défaut depuis toute la racine du dépôt :

```powershell
cd "CHEMIN_VERS_VOTRE_PROJET_ETUDIANT"
claude
```

> Ne copiez pas littéralement `CHEMIN_VERS_VOTRE_PROJET_ETUDIANT` : remplacez-le par le chemin réel affiché par VS Code ou l'Explorateur de fichiers.

### Outils utilisés dans les modules avancés

- **Module 7 :** SDK MCP Python ; suivez le `requirements.txt` du laboratoire lorsqu'il est fourni.
- **Module 9 :** Docker et Docker Compose, GitHub Actions et, pour la partie Linux/Ansible, WSL ou un environnement Linux de laboratoire.
- **Module 10 :** Python, sorties JSON et commandes Claude Code non interactives ; les exemples `--live` peuvent nécessiter une configuration d'accès et un budget d'utilisation.

---

## 6. Exécuter un laboratoire Python

Placez-vous dans **le dossier du laboratoire qui contient les fichiers attendus** (`requirements.txt`, `tests/`, etc.). Par exemple :

```powershell
# Adaptez ce chemin au dossier d'exercice réellement extrait
cd "CHEMIN_DU_LAB"

# Facultatif si le laboratoire requiert un environnement isolé
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Uniquement si requirements.txt existe
pip install -r requirements.txt

# Uniquement si un dossier tests existe
python -m unittest discover -s tests -v
```

Si l'activation PowerShell est bloquée, vous pouvez appeler directement `\.venv\Scripts\python.exe` sans modifier la politique d'exécution de Windows.

Les résultats attendus dépendent du module. Par exemple :

| Module | Version étudiant initiale | Correction préparée |
|---|---|---|
| 1 — Calcul TTC | 1 test sur 3 réussit | 3/3 |
| 2 — Moyenne | 2/3 | 3/3 |
| 3 — Classement | 2/6 | 6/6 |
| 4 — Audit via Skill | 2/2 (défaut à détecter, non à corriger) | 2/2 |
| 5 — Sous-agents | 2/4 | 4/4 |
| 6 — Hooks | 6/8 | 8/8 |
| 7 — MCP | 5/8 | 8/8 |
| 8 — Développement | 5/10 | 10/10 |
| 9 — DevOps | 1/11 | 11/11 |
| 10 — Automatisation | 1/12 | 12/12 |

**Ces résultats concernent les laboratoires préparés et vérifiés pour le cours**, pas nécessairement la version présente à tout moment dans GitHub. Les essais MCP réels, Docker, GitHub Actions ou Claude Code authentifié peuvent demander des vérifications supplémentaires ; la réussite des tests Python n'en constitue pas une preuve.

---

## 7. Ne pas confondre code de départ et correction

Quelques exemples pour éviter les malentendus :

- **Module 3 — `CLAUDE.md` :** il peut être **à créer** par l'étudiant. Il est donc normal qu'il n'existe pas encore dans son projet de départ.
- **Module 5 — `.claude/agents/revue-python.md` et `tests-python.md` :** ces agents sont **à créer pendant le laboratoire** ; ils existent dans la correction, pas nécessairement dans l'archive étudiant.
- **Module 6 — Hooks :** les scripts de protection et de journalisation peuvent être absents du projet de départ ; le fichier `edits.jsonl` doit être généré par l'exercice.
- **Module 8 — `return dict(etudiant)` :** cette instruction représente la solution d'un problème de référence de dictionnaire ; elle ne figure pas nécessairement dans le code initial.
- **Module 10 — `validator.py` :** certaines fonctions sont à compléter ; le mode `--live` est présent dans la correction, mais pas dans la version étudiant initiale.

Lorsque le formateur montre une version corrigée dans la vidéo, comparez-la avec votre **dossier de départ** avant de supposer qu'il manque un fichier.

---

## 8. Mettre à jour ses ressources sans perdre son travail

La meilleure pratique est d'avoir deux dossiers :

```text
Formation-claude-code/           # dépôt officiel cloné, conservé comme référence
Mes-exercices-Claude-Code/       # vos copies personnelles des labs
```

Sur Windows, vous pouvez copier un dossier de laboratoire depuis l'Explorateur de fichiers, puis ouvrir sa copie dans VS Code. Évitez de modifier les ZIPs originaux et de travailler directement dans un dossier `CORRECTION`.

Pour mettre à jour le dépôt de référence :

```powershell
cd Formation-claude-code
git status
git pull --ff-only
```

Si Git refuse la mise à jour en raison de modifications locales, sauvegardez ou déplacez d'abord votre travail. **N'utilisez pas `git reset --hard` ou `git clean -fd` pour régler ce problème** : ces commandes peuvent supprimer votre travail.

---

## 9. Questions fréquentes

**Dois-je cloner le dépôt à chaque nouveau module ?**  
Non. Un clonage suffit. Ouvrez ensuite le dossier correspondant au module et faites `git pull --ff-only` pour récupérer les nouveautés.

**Je ne veux pas installer Git : est-ce possible ?**  
Oui. Utilisez **Code → Download ZIP** sur GitHub, puis décompressez l'archive.

**Le formateur parle d'un fichier que je ne trouve pas.**  
Vérifiez d'abord le guide du module, puis la distinction entre **projet étudiant** et **correction** : le fichier peut faire partie de l'exercice à réaliser. Vérifiez également que vous avez extrait le ZIP du bon module.

**Tous les modules utilisent-ils la même application Python ?**  
Non. Plusieurs modules réutilisent le thème de la gestion des étudiants, mais les projets, fichiers et versions peuvent différer. Utilisez toujours les ressources propres au module en cours.

**Les réponses de Claude Code seront-elles identiques à la vidéo ?**  
Pas forcément. Les sorties d'un modèle peuvent changer selon la version, le contexte et les permissions. C'est pour cette raison que la formation insiste sur les **tests, les preuves et les validations**, pas uniquement sur le texte généré.

**Une commande `/agents` ou une autre commande présentée dans une vidéo ne fonctionne pas ?**  
Certaines interfaces et commandes ont évolué. Consultez la documentation officielle et, pour les sous-agents du module 5, utilisez les fichiers du projet `.claude/agents/*.md` indiqués dans le laboratoire.

**Je suis bloqué sur une erreur.**  
Copiez le message d'erreur exact, notez le module, le fichier concerné et la commande exécutée, puis consultez la section Questions-Réponses de votre plateforme de cours ou les [Issues GitHub](https://github.com/ngandoa/Formation-claude-code/issues) si elles sont utilisées pour le suivi du dépôt. Ne publiez jamais de clé API, token ou mot de passe.

---

## 10. Sécurité et bonnes pratiques

- Ne testez les Hooks ou scripts de suppression que dans des **projets d'exercice**.
- N'ajoutez jamais de secrets, `.env`, tokens ou identifiants réels à GitHub ou aux captures d'écran.
- Relisez les commandes et modifications proposées par une IA avant de les accepter.
- Utilisez Git pour comprendre les différences entre le code initial et le code modifié.
- Lisez les permissions demandées par Claude Code et préférez le principe du moindre privilège.
- Considérez les rapports d'audit automatisés comme des **aides à l'analyse**, jamais comme une certification de sécurité.

---

## 11. Ressources officielles et liens utiles

- **Code et ressources du cours :** https://github.com/ngandoa/Formation-claude-code
- **TeachMeMore :** https://teachmemore.fr/
- **Claude Code — prise en main :** https://code.claude.com/docs/en/quickstart
- **Claude Code — installation :** https://code.claude.com/docs/en/setup
- **Git :** https://git-scm.com/
- **VS Code :** https://code.visualstudio.com/
- **Python :** https://www.python.org/

---

## À propos

Formation conçue par **Armel NGANDO**, pour **TeachMeMore**. Elle s'adresse aux administrateurs systèmes et réseaux, développeurs, DevOps, ingénieurs Cloud et professionnels en reconversion qui souhaitent utiliser Claude Code avec méthode dans des projets réels.

**Notre méthode : comprendre → pratiquer → vérifier → expliquer.**

> Ce dépôt rassemble des supports pédagogiques. Les marques et services cités appartiennent à leurs propriétaires respectifs. Aucun lien officiel avec Anthropic n'est revendiqué.

**Dernière vérification de la structure racine GitHub : 5 décembre 2026.** Les contenus publiés peuvent évoluer.
