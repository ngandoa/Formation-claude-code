# Module 5 — Prompts pour le laboratoire

Ces prompts reprennent la mission de l’énoncé **original**. Ils s’utilisent dans la conversation principale de Claude Code, depuis `gestion-etudiants`.

## 1. Déléguer la revue

> Utilise explicitement le sous-agent revue-python pour examiner les fichiers Python et rapporter les problèmes confirmés. Ne modifie rien. Pour chaque anomalie, cite le fichier, le comportement problématique, la gravité et une recommandation.

## 2. Déléguer l’analyse de tests

> Utilise explicitement le sous-agent tests-python pour analyser les tests existants et recommander des scénarios supplémentaires. Ne modifie rien et n'exécute aucune commande.

## 3. Comparer les audits

> Fais une synthèse des deux rapports et présente un plan de correction sans modification. Distingue clairement les erreurs démontrées des hypothèses à vérifier.

## 4. Après lecture et accord sur le plan

> Corrige les cas confirmés dans la conversation principale, exécute les tests et résume les changements. Préserve l'interface publique de calculer_moyenne.

## Vérification

```powershell
python -m unittest discover -s tests -v
```

Ne suppose pas que Claude a correctement chargé l’agent : **vérifie la délégation effective**. Selon la version de Claude Code, la commande `/agents` montrée dans la slide 15 peut ne pas être disponible. Les sous-agents ne doivent ni corriger le code ni exécuter les tests dans ce lab ; ces actions appartiennent à la conversation principale.
