# Correction formateur — LAB 3.6

La fonction `classer_etudiants` utilise `sorted` avec une clé composée : `(-note, nom.casefold(), id)`. Le tri n'altère pas la liste originale. Le fichier `CLAUDE.md` est fourni à titre de modèle (le générateur `/init` peut produire un contenu différent).

```powershell
python -m unittest discover -s tests -v
python main.py
```

Critères de validation : note décroissante ; égalité déterministe ; liste vide sans erreur ; pas de mutation ; tests concluants.
