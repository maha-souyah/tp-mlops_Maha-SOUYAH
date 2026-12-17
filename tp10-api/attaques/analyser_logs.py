"""Affiche les logs des conteneurs et resume les evenements de securite observes."""
import subprocess

for nom in ("mauvais", "securisee"):
    print(f"=== Logs conteneur: {nom} ===")
    res = subprocess.run(["docker", "logs", nom], capture_output=True, text=True)
    lignes = (res.stdout + res.stderr).splitlines()
    for l in lignes[-15:]:
        print(" ", l)
