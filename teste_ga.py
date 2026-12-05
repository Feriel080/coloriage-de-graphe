import time
import random
import os
from helping_func import construire_graphe, coloration_valide
from genetic_alg import GA
from colorama import Fore, Style

random.seed(42)
os.makedirs("test_results", exist_ok=True)
Afrique = construire_graphe()
ga = GA(
    Afrique,
    GA.degre_maximum(Afrique) + 1,
    N=100,
    pc=0.8,
    pm=0.05,
    Gmax=500,
)
debut = time.perf_counter()
meilleur, couleurs, conflits, historique = ga.run()
duree = time.perf_counter() - debut

print(f"{Fore.GREEN}Couleurs utilisees = {Style.RESET_ALL}{couleurs}")
print(f"{Fore.RED}Conflits = {Style.RESET_ALL}{conflits}")
print(f"{Fore.BLUE}Temps = {Style.RESET_ALL}{duree:.3f} s")
print(f"{Fore.YELLOW}Coloration valide = {Style.RESET_ALL}{coloration_valide(meilleur, Afrique)}")

with open("test_results/coloration_afrique.txt", "w") as f:
    for pays, couleur in zip(Afrique.adjacence.keys(), meilleur):
        f.write(f"{pays} -> couleur {couleur}\n")
        
ga.afficher_coloration(meilleur)
ga.dessiner_coloration(meilleur, filename="test_results/coloration_afrique.png")
