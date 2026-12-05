import csv
import json
import os
import random
import statistics
import time

import matplotlib.pyplot as plt
import seaborn as sns

from genetic_alg import GA
from helping_func import construire_graphe

sns.set_theme('paper')

RECALCULER = False  # mettre True pour tout relancer
deja_sauvegarde = (
    os.path.exists("exp_results/tableau_Kmax.csv") and not RECALCULER
)

os.makedirs("exp_results", exist_ok=True)
os.makedirs("figures", exist_ok=True)

G = construire_graphe()
graines = list(range(1, 11))
delta = GA.degre_maximum(G)
SEUIL = 8  # "de maniere repetee" = au moins 8 succes sur 10

defauts = {
    "Kmax": delta + 1, "N": 100, "pc": 0.8, "pm": 0.05, "Gmax": 500,
    "q": 3, "nelite": 2,
    "type_selection": "tournoi", "type_croisement": "uniforme",
}

configs = [("base", "-", "defaut", {})]
for N in [20, 50, 100, 200]:
    configs.append(("N", "N", N, {"N": N})) # type: ignore
for pm in [0.01, 0.05, 0.1]:
    configs.append(("pm", "pm", pm, {"pm": pm})) # type: ignore
for pc in [0.6, 0.8, 0.95]:
    configs.append(("pc", "pc", pc, {"pc": pc})) # type: ignore
for sel in ["tournoi", "roulette"]:
    for cro in ["un_point", "uniforme"]:
        configs.append((
            "operateurs", "selection+croisement", f"{sel}+{cro}",
            {"type_selection": sel, "type_croisement": cro},
        ))
for K in range(delta + 1, 1, -1):
    configs.append(("Kmax", "Kmax", K, {"Kmax": K})) # type: ignore

toutes_les_runs = []
resumes = {}   # experience -> liste de lignes du tableau
runs_base = []

for experience, parametre, valeur, modifs in ([] if deja_sauvegarde else configs):
    options = {**defauts, **modifs}
    resultats = []

    for graine in graines:
        random.seed(graine)
        ga = GA(G, **options)
        debut = time.perf_counter()
        chromosome, couleurs, conflits, historique = ga.run()
        temps = time.perf_counter() - debut

        run = {
            "experience": experience,
            "parametre": parametre,
            "valeur": valeur,
            "graine": graine,
            "couleurs": couleurs,
            "conflits": conflits,
            "succes": conflits == 0,
            "generations": len(historique),
            "temps": temps,
        }
        resultats.append(run)
        toutes_les_runs.append(run)

        # sauvegarde de l'instance (solution + historique)
        nom = f"{experience}_{parametre}_{valeur}_graine{graine}"
        with open(f"exp_results/{nom}.json", "w") as f:
            json.dump({
                **options, **run,
                "chromosome": [int(c) for c in chromosome],
                "historique": [float(h) for h in historique],
            }, f)

        if experience == "base":
            runs_base.append({**run, "chromosome": chromosome, "historique": historique})

    valides = [r["couleurs"] for r in resultats if r["succes"]]
    ligne = {
        "experience": experience,
        "parametre": parametre,
        "valeur": valeur,
        "succes": len(valides),
        "K_min_valide": min(valides) if valides else "",
        "K_moyen": statistics.mean(r["couleurs"] for r in resultats),
        "generations_moyennes": statistics.mean(r["generations"] for r in resultats),
        "temps_moyen": statistics.mean(r["temps"] for r in resultats),
    }
    resumes.setdefault(experience, []).append(ligne)
    print(ligne)

# ---- Tableaux CSV ----
if not deja_sauvegarde:
    with open("exp_results/toutes_les_runs.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=toutes_les_runs[0].keys())
        w.writeheader()
        w.writerows(toutes_les_runs)

    for experience, lignes in resumes.items():
        with open(f"exp_results/tableau_{experience}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=lignes[0].keys())
            w.writeheader()
            w.writerows(lignes)

if deja_sauvegarde:
    runs_base = []
    for graine in graines:
        with open(f"exp_results/base_-_defaut_graine{graine}.json") as f:
            runs_base.append(json.load(f))

    with open("exp_results/tableau_Kmax.csv") as f:
        resumes = {"Kmax": [
            {"valeur": int(l["valeur"]), "succes": int(l["succes"])}
            for l in csv.DictReader(f)
        ]}
        
# ---- meilleure execution + courbe de convergence ----
valides = [r for r in runs_base if r["succes"]]
meilleure = min(valides or runs_base, key=lambda r: r["couleurs"])
print(f"Meilleur K = {meilleure['couleurs']} (graine {meilleure['graine']})")

for r in runs_base:
    plt.plot(range(1, len(r["historique"]) + 1), r["historique"], color="lightgray")
plt.plot(
    range(1, len(meilleure["historique"]) + 1), meilleure["historique"],
    color="red", label=f"meilleure (graine {meilleure['graine']})",
)
plt.xlabel("Generation")
plt.ylabel("Meilleur cout")
plt.title("Courbe de convergence")
plt.legend()
plt.savefig("figures/convergence.png", dpi=300)
plt.close()

GA(G, delta + 1).dessiner_coloration(
    meilleure["chromosome"], filename="figures/coloration_meilleure.png"
)

# ---- plus petit Kmax valide de maniere repetee ----
bons = [l["valeur"] for l in resumes["Kmax"] if l["succes"] >= SEUIL]
if bons:
    print(f"Plus petit Kmax avec >= {SEUIL}/10 succes : {min(bons)} (borne theorique : 4)")
else:
    print("Aucun Kmax n'atteint le seuil de succes.")