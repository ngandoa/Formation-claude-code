# Module 1 — Guide étudiant : découverte et première manipulation

**Ce guide accompagne les vidéos existantes.** Il correspond aux 16 diapositives du support d'origine, et renvoie à un projet d'exercice **complémentaire créé pour ce kit**. Les vidéos n'ont pas été analysées image par image : les repères sont par slide, pas par minute.

## Avant de commencer

Téléchargez le PowerPoint et le dossier `projet_ttc` (version étudiant). Ouvrez-les dans VS Code. Python 3 est nécessaire pour refaire le lab. Pour `claude`, il faut une installation et une authentification opérationnelles ; l'installation détaillée est annoncée dans la section suivante du support original. Si l'outil n'est pas disponible, les premières étapes se font sans lui.

**Règle d'orientation :** [SUPPORT] = regarder le PowerPoint ; [VS CODE] = ouvrir un fichier ; [TERMINAL] = exécuter une commande ; [CLAUDE CODE] = montrer/lancer un prompt ; [AUTONOME] = réaliser un exercice. Ces étiquettes ne prétendent pas indiquer le cadrage exact de la vidéo enregistrée.

## Parcours de la vidéo — slide par slide

| Slide | Ce que vous étudiez | Où regarder / quoi ouvrir | Votre action |
|---|---|---|---|
| 1 — Découverte | Présentation du parcours | **[SUPPORT]** slide 1 | Repérer l'objectif de la section. |
| 2 — Promesse | Comprendre, choisir, agir | **[SUPPORT]** slide 2 | Identifier les trois objectifs. |
| 3 — Parcours | Comprendre → préparer → construire → appliquer | **[SUPPORT]** slide 3 | Situer le lab dans l'ensemble du cours. |
| 4 — Définition | Utilisateur, agent, environnement, résultat | **[SUPPORT]** slide 4 | Expliquer qui approuve les changements. |
| 5 — Cycle | Comprendre, planifier, agir, vérifier | **[SUPPORT]** slide 5 | Mémoriser les quatre phases. |
| 6 — Comparaison | Chatbot, assistant IDE, agent | **[SUPPORT]** slide 6 | Distinguer réponse et action outillée. |
| 7 — Cas d'usage | Développement, DevOps, Sysadmin, qualité | **[SUPPORT]** slide 7 | Choisir un usage pertinent. |
| 8 — Limites | Erreurs, contexte, coûts, sécurité | **[SUPPORT]** slide 8 | Citer deux limites concrètes. |
| 9 — Sécurité | Cadrer, approuver, tester | **[SUPPORT]** slide 9 | Conserver le projet dans un dossier de lab sans secrets. |
| 10 — Prérequis | Ordinateur, outils, projet Python | **[SUPPORT]**, puis **[VS CODE]** `projet_ttc/` | Vérifier Python avec `python --version`. |
| 11 — Bug TTC | Fonction `total_ttc` erronée | **[VS CODE]** `prix.py`, fonction `total_ttc` ; puis `app.py` | **[TERMINAL]** `python app.py` : voir 80.00 € au lieu de 120.00 €. |
| 12 — Prompt | Demander une analyse avant les modifications | **[SUPPORT]** slide 12 ; puis **[CLAUDE CODE]** dans `projet_ttc/` | Copier le prompt depuis `EXERCICES.md`, ne rien modifier avant validation. |
| 13 — Validation | Bug expliqué, modification minimale, test, diff | **[VS CODE]** `tests/test_prix.py` ; **[TERMINAL]** tests | Vérifier les trois résultats attendus, puis relancer après correction. |
| 14 — Exercice | Analyse, correction, preuve | **[AUTONOME]** `EXERCICES.md` et `RAPPORT_ETUDIANT.md` | Remplir les trois livrables. |
| 15 — Synthèse | Piloter, pas déléguer aveuglément | **[SUPPORT]** slide 15 | Reformuler le workflow. |
| 16 — Sources | Documentation officielle | **[SUPPORT]** slide 16 | Consulter les liens en cas de changement d'interface. |

## Comprendre le laboratoire : quel fichier regarder ?

### `prix.py` — La cause du problème (slide 11)

La fonction originale du support est `total_ttc(prix_ht, taux_tva)` et soustrait la TVA au lieu de l'ajouter. Ici, nous avons placé **exactement cette expression de départ** dans un petit module Python.

```python
def total_ttc(prix_ht: float, taux_tva: float) -> float:
    return prix_ht - prix_ht * taux_tva
```

Pour `prix_ht=100` et `taux_tva=0.20`, le calcul incorrect donne 80. Le calcul attendu donne 120. La correction est à produire par l'étudiant.

### `app.py` — Voir le comportement (slide 11)

Ce fichier lance l'exemple avec 100 € HT et 20 % de TVA. Il affiche la valeur produite et la valeur attendue.

```powershell
python app.py
```

### `tests/test_prix.py` — Apporter une preuve (slide 13)

Les tests vérifient la TVA à 20 %, l'absence de TVA et un autre taux. Ils permettent de vérifier que la correction n'a pas seulement changé l'affichage.

```powershell
python -m unittest discover -s tests -v
```

**Avant correction :** deux tests échouent volontairement, celui à TVA zéro réussit. **Après correction :** les trois tests doivent réussir.

### `EXERCICES.md` — Travail à rendre (slide 14)

Lisez les consignes, effectuez les manipulations et complétez `RAPPORT_ETUDIANT.md`. Ne lisez la correction qu'après avoir essayé.

## Mini-lexique

- **Prix HT** : prix sans taxe ; **prix TTC** : prix incluant la taxe.
- **Taux décimal** : 20 % s'écrit `0.20`.
- **Prompt** : demande adressée à Claude Code.
- **Diff** : comparaison des modifications entre deux versions d'un fichier.
- **Test unitaire** : vérification automatique d'un petit comportement du programme.

## Pour terminer

Vous savez diagnostiquer un bug simple, proposer une correction, vérifier un résultat et documenter le travail. La configuration détaillée de Claude Code fait partie de la suite du parcours.
