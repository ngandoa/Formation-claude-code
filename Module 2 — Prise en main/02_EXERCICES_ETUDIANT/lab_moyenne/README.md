# LAB 01 — Calcul de moyenne (version étudiant)

Le programme `notes.py` contient volontairement un défaut. **Ne pas remplacer par la correction avant l’exercice.**

Dans PowerShell, depuis ce dossier :

```powershell
python notes.py
python -m unittest -v
```

La première commande affiche une moyenne puis échoue sur `ZeroDivisionError` ; les tests ne doivent pas tous réussir initialement. Corriger la fonction `calculer_moyenne` pour produire `ValueError` sur liste vide et réussir les trois tests. Les tests sont fournis pour faciliter la vérification, mais ils ne sont pas un corrigé de la fonction.
