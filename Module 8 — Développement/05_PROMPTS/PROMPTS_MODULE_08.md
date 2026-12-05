# Module 8 — Prompts pour accompagner les démonstrations

Ces prompts sont des guides reproductibles : les réponses réelles de Claude Code varient. Ne pas accepter les modifications sans contrôle.

## Vidéo 8.1 — Workflow professionnel : analyser, planifier, modifier, vérifier

```text
Cartographie ce projet sans modifier aucun fichier. Indique les points d’entrée, les fonctions publiques, les dépendances et les tests disponibles. Cite les fichiers concernés.
```

## Vidéo 8.2 — Explorer une base de code existante

```text
Analyse le parcours des données de donnees.py vers main.py. Identifie les fonctions publiques, les cas limites et les risques. Cite les lignes concernées sans modifier de fichier.
```

## Vidéo 8.3 — Planifier avant de modifier

```text
Analyse les échecs de tests de ce projet. Propose un plan en étapes avec les fichiers concernés, les causes probables, les cas limites et les tests à relancer. Ne modifie aucun fichier.
```

## Vidéo 8.4 — Déboguer avec Claude Code

```text
À partir de test_moyenne_liste_vide, explique pourquoi moyenne([]) échoue et propose le plus petit correctif qui retourne None. Préserve l’interface publique. Montre le diff avant modification.
```

## Vidéo 8.5 — Refactoriser sans régression

```text
Compare services.py de départ et les modifications proposées. Identifie les effets de bord, les répétitions et les éléments refactorisables. Conserve les fonctions publiques et vérifie les tests.
```

## Vidéo 8.6 — Écrire des tests unitaires utiles

```text
Lis tests/test_services.py et classe les cas en nominal, limites, erreurs d’entrée et protection contre les effets de bord. N’ajoute aucun test redondant sans justification.
```

## Vidéo 8.7 — Git et collaboration

```text
Examine git diff -- services.py et signale toute modification superflue ou régression possible. Ne crée aucun commit avant ma validation.
```

## Vidéo 8.8 — Revue de code assistée par IA

```text
Réalise une revue de code en lecture seule du diff Git. Classe tes remarques par gravité et pour chacune cite le fichier, le comportement problématique, une preuve et un test possible. Ne modifie aucun fichier.
```

## Vidéo 8.9 — Laboratoire final : moderniser gestion-etudiants

```text
Mission : moderniser le projet gestion-etudiants selon CLAUDE.md. Commence par un plan sans modification. Ensuite, corrige les cas limites en préservant les fonctions publiques et vérifie les dix tests.
```
