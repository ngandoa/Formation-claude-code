# Vérifications et errata — module 5

## Provenance

Tous les fichiers Python et le PowerPoint viennent du kit original `TeachMeMore_Module_05_Kit_Complet.zip`, sans modifications. Les guides et prompts sont des **documents complémentaires**.

## Test réel de la version étudiant

Commande : `python -m unittest discover -s tests -v`, exécutée dans `03_LAB_ETUDIANT/gestion-etudiants`.

- `test_trois_etudiants` : OK
- `test_un_etudiant` : OK
- `test_liste_vide` : **ERROR**, `ZeroDivisionError`, car `calculer_moyenne([])` divise par zéro ; le test attend un `ValueError`.
- `test_note_invalide` : **FAIL**, car `calculer_moyenne([{"note":25}])` n’émet pas de `ValueError`.

Ainsi la formulation de la **slide 21 « 2 en erreur »** est imprécise : il y a bien **deux tests non réussis, mais l’un est un ERROR et l’autre est un FAIL**.

## Test réel de la version formateur

Même commande dans `04_CORRECTION_FORMATEUR/gestion-etudiants` : **4/4 OK**.

## Agents et compatibilité

Le projet étudiant n'inclut pas les deux agents terminés ; le dossier `.claude/agents` contient seulement `README.md`. Les deux fichiers finaux se trouvent dans la correction. La slide 15 mentionne `/agents`, commande qui peut ne pas être proposée dans la version de Claude Code utilisée. Le test local vérifie le code Python, **pas** la capacité d'une installation Claude Code à charger ou exécuter les sous-agents.
