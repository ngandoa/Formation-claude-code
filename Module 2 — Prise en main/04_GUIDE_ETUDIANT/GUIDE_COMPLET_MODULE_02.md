# MODULE 02 — Guide de suivi étudiant fondé sur les vrais fichiers

**TeachMeMore — Claude Code : premières interactions**  
**16 diapositives • 7 leçons • laboratoire Python**

Ce guide accompagne **les vidéos déjà enregistrées** : il ne demande pas de les refaire. Les références « slide » sont celles du PowerPoint inclus. Les vidéos finales ne sont pas disponibles ici ; aucun minutage précis n'est donc inventé.

## Avant de commencer

1. Ouvre `01_SUPPORT/TeachMeMore_Module_02_16_Slides.pptx` en parallèle de la vidéo.
2. Ouvre `02_EXERCICES_ETUDIANT/` dans VS Code.
3. Vérifie Python dans PowerShell avec `python --version` et Claude Code avec `claude --version`.
4. **Règle de lecture** : regarde le PowerPoint pour les notions ; VS Code pour le code cité ; le terminal pour les commandes, les erreurs et les tests ; Claude Code pour les prompts et les réponses réelles.
5. Mets la vidéo en pause avant chaque commande afin de refaire l'action, puis compare le résultat.

## Leçon 2.1 — Découvrir l'interface (slides 1–3)

**À regarder : PowerPoint.** La slide 3 compare conversation textuelle et agent utilisant des outils. **À ouvrir ensuite : PowerShell**, dans ton dossier de travail. Aucune ligne de code Python n'est nécessaire pour comprendre ces trois slides.

```powershell
New-Item -ItemType Directory -Force "$HOME\teachmemore-labs\module-02"
Set-Location "$HOME\teachmemore-labs\module-02"
claude
```

Dans Claude Code, envoie :

```text
Explique ce que tu peux faire dans le dossier courant. N'utilise aucun outil, ne crée aucun fichier et ne lance aucune commande.
```

**Ce que tu dois observer :** une explication textuelle n'est pas une modification de ton disque. Vérifie dans l'explorateur que rien n'a été créé par cette demande.

## Leçon 2.2 — Les commandes essentielles (slides 4–5)

**À regarder :** slide 4 pour distinguer **PowerShell** de **l'interface Claude Code**, puis slide 5 pour les commandes internes.

| Où regarder ? | Commande | Utilité |
|---|---|---|
| PowerShell, hors session Claude | `claude --version` | Afficher la version installée |
| Dans Claude Code | `/help` | Voir les commandes disponibles |
| Dans Claude Code | `/status` | Examiner la session |
| Dans Claude Code | `/doctor` | Diagnostic, selon la version |
| Dans Claude Code | `/model` | Voir les modèles proposés |

**Ne saisis pas une commande `/help` dans PowerShell.** Les commandes internes disponibles peuvent varier selon les versions.

## Leçon 2.3 — Formuler une demande précise (slides 6–7)

**À regarder : PowerPoint**, notamment les quatre éléments de la slide 7 : contexte, objectif, contraintes, validation. **À faire : Claude Code**, sans ouvrir de fichier de projet.

**Essai A :** `Comment améliorer un programme Python ?`

**Essai B :**

```text
Je prépare un exercice Python pour débutants. Donne une méthode en cinq étapes pour diagnostiquer un script qui échoue. Explique chaque étape simplement. Ne modifie aucun fichier et n'exécute aucune commande. Termine par une liste de vérifications.
```

**Contrôle :** repère la différence de précision, sans considérer la réponse de Claude comme une validation de ton programme.

## Leçon 2.4 — Explorer un projet (slides 8–9)

**PowerPoint :** slide 8 pour la méthode d'exploration, slide 9 pour l'exemple `def saluer(nom)`.

**VS Code :** ouvre **`02_EXERCICES_ETUDIANT/projet_decouverte/app.py`**, retrouve :

```python
def saluer(nom):
    return f"Bonjour {nom}"
```

**Terminal PowerShell**, depuis le dossier `projet_decouverte` :

```powershell
python app.py
claude --permission-mode plan
```

**Claude Code :**

```text
Explore ce projet, explique le rôle des fichiers et le fonctionnement du programme. Signale les limites éventuelles. Ne modifie aucun fichier ; présente une synthèse pour un débutant.
```

**Ce que tu dois vérifier :** `python app.py` affiche « Bonjour Etudiant ». Compare la description de Claude avec le contenu réel de `app.py`. N'imagine pas d'autres fichiers : ce petit projet n'en a qu'un.

## Leçon 2.5 — Contrôler les permissions (slides 10–11)

**PowerPoint :** observe le circuit de contrôle de la slide 10. **PowerShell :** lance la session suivante depuis le projet de découverte :

```powershell
claude --permission-mode plan
```

**Claude Code :**

```text
Je souhaite ajouter une multiplication dans app.py. Analyse l'application et propose uniquement un plan : fichiers concernés, changements, risques et tests. Ne fais aucune modification.
```

**VS Code :** reviens à `app.py` et vérifie que le fichier est inchangé pendant cette phase de planification. **Important :** écrire « ne modifie rien » dans un prompt ne remplace pas le contrôle effectif des permissions.

## Leçon 2.6 — Contexte et reprise (slides 12–13)

**PowerPoint :** slide 12 (contexte conversationnel) puis slide 13 (fichiers du projet conservés sur disque).

**Claude Code :** consulte `/help` avant d'utiliser les commandes proposées sur les slides (`/clear`, `/compact`, `/context`), car les options peuvent dépendre de la version.

**PowerShell**, après avoir quitté Claude Code et en restant dans le même dossier :

```powershell
claude --continue
```

**Point clé :** reprendre ou effacer une conversation n'efface pas `app.py`. Vérifie la présence du fichier dans VS Code.

## Leçon 2.7 — LAB 01 : corriger un bug Python (slides 14–16)

**PowerPoint :** slide 14 = scénario ; slide 15 = fonction défaillante ; slide 16 = méthode reproduire → analyser → corriger → vérifier.

**VS Code :** ouvre **`02_EXERCICES_ETUDIANT/lab_moyenne/notes.py`** et recherche :

```python
def calculer_moyenne(notes):
    return sum(notes) / len(notes)
```

**Pourquoi cela plante-t-il ?** `len([])` vaut `0` : pour une liste vide, le programme tente une division par zéro.

**PowerShell**, depuis `lab_moyenne` :

```powershell
python notes.py
python -m unittest -v
```

**Résultat de départ :** moyenne `15.0` pour les trois notes, puis `ZeroDivisionError`. Le test de la liste vide échoue également : c'est volontaire.

**Claude Code, investigation en mode Plan :**

```powershell
claude --permission-mode plan
```

```text
Analyse notes.py et explique la cause de l'erreur. Décris le résultat attendu pour une liste vide. N'effectue aucune modification ; propose deux stratégies et leurs conséquences.
```

**Ensuite**, quitte le mode Plan ou change de mode selon ton interface. Autorise explicitement la modification du projet d'exercice, puis utilise :

```text
Corrige calculer_moyenne afin qu'une liste vide provoque une ValueError explicite. Conserve le comportement pour les listes non vides. Examine test_notes.py, présente le diff de notes.py et demande mon accord avant d'exécuter les tests.
```

**PowerShell :**

```powershell
python notes.py
python -m unittest -v
```

**Résultat attendu après correction :** l'application gère proprement la liste vide et les **trois tests passent**. Compare ensuite avec `03_CORRECTION_FORMATEUR/notes.py` ; les tests de référence sont dans `03_CORRECTION_FORMATEUR/test_notes.py`.

### Travail personnel

- Explique avec tes mots pourquoi `ZeroDivisionError` apparaît avant la correction.
- Quel avantage y a-t-il à produire un `ValueError` explicite ?
- Identifie le rôle de `test_moyenne_normale`, `test_une_note` et `test_liste_vide` dans `test_notes.py`.
- Explique pourquoi tu dois revoir le diff et les permissions, même lorsque Claude propose une solution correcte.

## Fin de module — liste de vérification

- [ ] Je sais distinguer une commande PowerShell d'une commande interne Claude Code.
- [ ] Je sais formuler une demande avec contexte, objectif, contraintes et validation.
- [ ] Je peux retrouver `saluer` dans `projet_decouverte/app.py`.
- [ ] Je peux retrouver `calculer_moyenne` dans `lab_moyenne/notes.py`.
- [ ] Je sais reproduire puis corriger le bug de liste vide.
- [ ] J'obtiens trois tests verts après correction.

**Provenance :** PowerPoint, conducteur et lab du kit original du module 2. `projet_decouverte/app.py` est un fichier ajouté ici à partir de la démonstration décrite dans le conducteur. `lab_moyenne/test_notes.py` est une copie des tests de référence mise à disposition dans le dossier étudiant pour faciliter la validation. Le code `notes.py` du starter et de la correction a été conservé.
