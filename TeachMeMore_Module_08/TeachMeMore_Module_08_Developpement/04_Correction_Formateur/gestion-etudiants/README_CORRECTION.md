# Module 8 — Correction formateur

La correction traite les quatre familles de défauts du fichier `services.py` :
- liste vide dans `moyenne` et `statistiques` ;
- tri décroissant avec départage alphabétique ;
- validation des identifiants ;
- copie des données renvoyées au client pour limiter les modifications accidentelles.

Exécution : `python -m unittest discover -s tests -v`
Résultat attendu : 10 tests réussis.

En tournage : exécuter les mêmes tests dans la version étudiant pour reproduire les échecs, puis dans la correction pour constater la réussite. Le comportement réel de Claude Code devra être testé sur la machine du formateur.
