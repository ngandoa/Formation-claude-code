# Module 10 — Prompts et commandes en lien avec les fichiers d’origine

## Explorer le laboratoire (Claude Code)

```text
Lis README.md, schema.json, validator.py, audit_runner.py et tests/test_audit.py. Explique le rôle de chaque fichier sans rien modifier. Signale les TODO et la différence entre le mode mock et le mode live.
```

## Planifier le validateur

```text
Analyse les 12 tests de tests/test_audit.py et le contenu de schema.json. Propose un plan précis pour implémenter validate_envelope() dans validator.py, sans modifier de fichier. Explique les cas de rejet et pourquoi ne pas muter le payload.
```

## Planifier l’orchestrateur

```text
Lis audit_runner.py et tests/test_audit.py. Propose un plan pour compléter produce_report() avec validation avant publication et écriture atomique. Ne modifie aucun fichier à cette étape.
```

## Demander une revue avant correction

```text
Vérifie que les modifications de validator.py et audit_runner.py répondent aux tests. N’exécute pas de commande destructive. Rends un rapport avec les éventuels cas manquants et les tests à relancer.
```

## Commandes PowerShell

```powershell
python --version
python -m unittest discover -s tests -v
python audit_runner.py --mock fixtures/claude_valid.json --output reports/audit.json
Get-Content reports/audit.json
python audit_runner.py --mock fixtures/claude_invalid.json --output reports/invalid.json
$LASTEXITCODE
```

## Commande Claude en mode non interactif (nécessite l’installation et la connexion)

```powershell
claude --version
claude -p "Résume README.md" --tools "Read" --permission-mode plan
```

**Remarque :** `--live` n’est pas disponible dans `audit_runner.py` étudiant ; la correction seule le propose. Il peut générer un coût et nécessite une authentification. Pour le cours, le mock est suffisant.
