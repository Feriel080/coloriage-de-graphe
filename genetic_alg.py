import random
import matplotlib.pyplot as plt
import networkx as nx
from typing import List, Optional, Sequence
from Graph import Graphe
from helping_func import (
    evaluer,
    generer_population,
    nb_conflits,
    nb_couleurs,
)


class GA:
    """Algorithme genetique pour la coloration d'un graphe."""

    def __init__(
        self,
        G: Graphe,
        Kmax: int,
        N: int = 100,
        pc: float = 0.8,
        pm: float = 0.05,
        Gmax: int = 500,
        q: int = 3,
        nelite: int = 2,
        type_selection: str = "tournoi",
        type_croisement: str = "uniforme",
        lam: Optional[float] = None,
    ):
        if N < 1:
            raise ValueError("N doit etre strictement positif.")
        if not 0 <= pc <= 1:
            raise ValueError("pc doit etre compris entre 0 et 1.")
        if not 0 <= pm <= 1:
            raise ValueError("pm doit etre compris entre 0 et 1.")
        if Gmax < 1:
            raise ValueError("Gmax doit etre strictement positif.")
        if Kmax < 1:
            raise ValueError("Kmax doit etre strictement positif.")
        if q < 1:
            raise ValueError("q doit etre strictement positif.")
        if not 0 <= nelite <= N:
            raise ValueError("nelite doit etre compris entre 0 et N.")
        if type_selection not in {"tournoi", "roulette"}:
            raise ValueError("type_selection doit etre 'tournoi' ou 'roulette'.")
        if type_croisement not in {"un_point", "uniforme"}:
            raise ValueError("type_croisement doit etre 'un_point' ou 'uniforme'.")

        self.G = G
        self.Kmax = Kmax
        self.N = N
        self.pc = pc
        self.pm = pm
        self.Gmax = Gmax
        self.q = q
        self.nelite = nelite
        self.type_selection = type_selection
        self.type_croisement = type_croisement
        self.lam = float(Kmax + 1 if lam is None else lam)

    @staticmethod
    def degre_maximum(G: Graphe) -> int:
        """Retourne le plus grand degre du graphe."""
        if not G.adjacence:
            return 0
        return max(len(voisins) for voisins in G.adjacence.values())

    def selection_tournoi(
        self,
        pop: Sequence[Sequence[int]],
        cout: Sequence[float],
    ) -> List[int]:
        taille = self.q
        if not pop:
            raise ValueError("La population ne peut pas être vide.")
        if len(pop) != len(cout):
            raise ValueError("pop et cout doivent avoir la même taille.")
        if taille < 1:
            raise ValueError("La taille du tournoi doit être strictement positive.")

        participants = random.sample(range(len(pop)), k=min(taille, len(pop)))
        gagnant = min(participants, key=lambda i: cout[i])
        return list(pop[gagnant])

    def selection_roulette(
        self,
        pop: Sequence[Sequence[int]],
        cout: Sequence[float],
    ) -> List[int]:
        if not pop:
            raise ValueError("La population ne peut pas être vide.")
        if len(pop) != len(cout):
            raise ValueError("pop et cout doivent avoir la même taille.")

        fitness = [1.0 / (1.0 + c) for c in cout]
        return list(random.choices(pop, weights=fitness, k=1)[0])

    def croisement_un_point(self, p1: Sequence[int], p2: Sequence[int]):
        if len(p1) != len(p2):
            raise ValueError("Les deux parents doivent avoir la même longueur.")

        point = random.randint(1, len(p1) - 1)
        enfant1 = list(p1[:point]) + list(p2[point:])
        enfant2 = list(p2[:point]) + list(p1[point:])
        return enfant1, enfant2

    def croisement_uniforme(self, p1: Sequence[int], p2: Sequence[int]):
        if len(p1) != len(p2):
            raise ValueError("Les deux parents doivent avoir la même longueur.")

        enfant1 = []
        enfant2 = []
        for g1, g2 in zip(p1, p2):
            if random.random() < 0.5:
                enfant1.append(g1)
                enfant2.append(g2)
            else:
                enfant1.append(g2)
                enfant2.append(g1)
        return enfant1, enfant2

    def mutation(self, C: Sequence[int]) -> List[int]:
        probabilite = self.pm   
        if probabilite < 0 or probabilite > 1:
            raise ValueError("pm doit être compris entre 0 et 1.")

        mutant = list(C)
        couleurs_possibles = range(self.Kmax)
        for i, ancienne_couleur in enumerate(mutant):
            if random.random() < probabilite:
                alternatives = [
                    couleur for couleur in couleurs_possibles
                    if couleur != ancienne_couleur
                ]
                mutant[i] = (
                    random.choice(alternatives)
                    if alternatives
                    else ancienne_couleur
                )
        return mutant

    def elitisme(self, pop: Sequence[Sequence[int]], cout: Sequence[float]) -> List[List[int]]:
        nombre = self.nelite
        if len(pop) != len(cout):
            raise ValueError("pop et cout doivent avoir la même taille.")
        if nombre < 0:
            raise ValueError("nelite ne peut pas être négatif.")

        meilleurs_indices = sorted(
            range(len(pop)),
            key=lambda i: cout[i],
        )[:min(nombre, len(pop))]
        return [list(pop[i]) for i in meilleurs_indices]

    def run(self):
        n = len(self.G.adjacence)
        population = generer_population(self.N, n, self.Kmax)
        historique: List[float] = []
        meilleure_solution = list(population[0])
        meilleure_valeur = evaluer(meilleure_solution, self.G, self.lam)

        for _ in range(self.Gmax):
            cout = [
                evaluer(individu, self.G, self.lam)
                for individu in population
            ]
            indice = min(range(len(population)), key=lambda i: cout[i])
            if cout[indice] < meilleure_valeur:
                meilleure_valeur = cout[indice]
                meilleure_solution = list(population[indice])

            historique.append(meilleure_valeur)
            if nb_conflits(meilleure_solution, self.G) == 0:
                break

            elites = self.elitisme(population, cout)
            nouvelle_population = [list(individu) for individu in elites]

            while len(nouvelle_population) < self.N:
                if self.type_selection == "tournoi":
                    parent1 = self.selection_tournoi(population, cout)
                    parent2 = self.selection_tournoi(population, cout)
                else:
                    parent1 = self.selection_roulette(population, cout)
                    parent2 = self.selection_roulette(population, cout)

                if random.random() < self.pc:
                    if self.type_croisement == "un_point":
                        enfant1, enfant2 = self.croisement_un_point(parent1, parent2)
                    else:
                        enfant1, enfant2 = self.croisement_uniforme(parent1, parent2)
                else:
                    enfant1, enfant2 = list(parent1), list(parent2)

                nouvelle_population.append(self.mutation(enfant1))
                if len(nouvelle_population) < self.N:
                    nouvelle_population.append(self.mutation(enfant2))

            population = nouvelle_population

        return (
            meilleure_solution,
            nb_couleurs(meilleure_solution),
            nb_conflits(meilleure_solution, self.G),
            historique,
        )

    def afficher_coloration(self, C):
        sommets = list(self.G.adjacence)
        coloration = {
            pays: int(C[i])
            for i, pays in enumerate(sommets)
        }
        for pays, couleur in coloration.items():
            print(f"{pays} -> couleur {couleur}")
        return coloration

    def dessiner_coloration(self, C, titre="Coloration de la carte de l'Afrique", filename = "coloration_afrique.png"):
        graphe_visuel = nx.Graph()
        sommets = list(self.G.adjacence)
        graphe_visuel.add_nodes_from(sommets)
        graphe_visuel.add_edges_from(self.G.obtenir_aretes())

        positions = nx.spring_layout(graphe_visuel, seed=42)
        
        plt.figure(figsize=(10, 5))
        nx.draw(
            graphe_visuel,
            positions,
            with_labels=True,
            node_color=list(C),
            cmap=plt.cm.tab20,
            node_size=200,
            font_size=6,
        )
        plt.title(titre)
        plt.savefig(filename, dpi=300)
        plt.close()

    def tracer_convergence(self, historique):
        plt.plot(range(1, len(historique) + 1), historique)
        plt.xlabel("Generation")
        plt.ylabel("Meilleur cout")
        plt.title("Courbe de convergence")
        plt.grid(True)
        plt.savefig("convergence.png", dpi=300)
        plt.close()