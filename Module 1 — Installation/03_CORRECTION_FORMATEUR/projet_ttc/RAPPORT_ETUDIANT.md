# Rapport — Correction

- Cause du bug : la formule soustrait la TVA au lieu de l'ajouter.
- Résultat initial pour 100 € HT, TVA 20 % : 80.00 EUR.
- Correction proposée : `return prix_ht + prix_ht * taux_tva`.
- Commande de tests : `python -m unittest discover -s tests -v`.
- Résultat des tests : les trois tests passent.
