# TeachMeMore — Lab MCP, Windows PowerShell

## Préparer l'environnement
```powershell
cd "C:\CHEMIN\VERS\teachmemore-mcp"
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```
Si Python 3.12 ou supérieur est disponible : `py -3 -m venv .venv` convient aussi.

## Ajouter à Claude Code — exemple PowerShell
Toujours depuis la racine du projet :
```powershell
$python = (Resolve-Path .\.venv\Scripts\python.exe).Path
$server = (Resolve-Path .\server.py).Path
claude mcp add --scope local --transport stdio teachmemore-etudiants -- $python $server
claude mcp list
claude
```
Dans Claude Code, taper `/mcp` puis demander « Utilise liste_des_etudiants du serveur MCP TeachMeMore et affiche le résultat. »

## Réinitialiser
```powershell
claude mcp remove teachmemore-etudiants
```

Le serveur est lancé par Claude Code. Ne pas l'exécuter dans la même console pour ensuite attendre un menu : `python server.py` attend normalement le protocole MCP sur stdin.
