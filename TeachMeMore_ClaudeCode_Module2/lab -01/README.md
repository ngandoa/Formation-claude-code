# LAB 01 — Diagnostiquer un script Python avec Claude Code

## Compétences
- Lire et comprendre un projet via Claude Code.
- Reproduire une panne et interpréter une traceback.
- Exiger un plan avant modification.
- Examiner les permissions et le diff.
- Exécuter et interpréter des tests.

## Préparation Windows PowerShell
```powershell
mkdir "$HOME\teachmemore-labs\module-02" -Force
cd "$HOME\teachmemore-labs\module-02"
# Copier le dossier starter dans ce répertoire avant de continuer.
cd starter
python --version
python notes.py
```

Résultat attendu : première moyenne `15.0`, puis exception `ZeroDivisionError`.

## Prompt A — Investigation sans modification
```text
Analyse notes.py et explique la cause de l'erreur. Décris le résultat attendu pour une liste vide. N'effectue aucune modification; propose deux stratégies et leurs conséquences.
```
Pour une garantie de lecture seule : lancer une session avec `claude --permission-mode plan` avant d'envoyer la demande.

## Prompt B — Modification autorisée après validation
```text
Après validation de ton plan, fais lever ValueError si la liste de notes est vide. Garde le comportement pour une liste normale. Ajoute trois tests avec unittest pour une liste normale, une note et une liste vide. Présente les modifications, puis demande avant d'exécuter les tests.
```

## Vérification
- Examiner les fichiers modifiés, puis exécuter `python -m unittest -v`.
- Vérifier le code et le comportement : un test qui passe ne prouve pas à lui seul l'absence de bug.
- La solution de référence est dans `correction/`.

## Attention
Ne filme pas les jetons d'authentification, clés API ou chemins contenant des données personnelles. Les opérations réelles dépendent du mode de permissions en vigueur.
