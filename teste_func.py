from Graph import Graphe
from helping_func import nb_conflits, nb_couleurs, coloration_valide


graphe = Graphe(
    adjacence={
        "A": ["B"],
        "B": ["A", "C"],
        "C": ["B"],
    }
)

C1 = [0, 1, 0]
print("Couleurs utilisees :", nb_couleurs(C1))
print("Nombre de conflits :", nb_conflits(C1, graphe))
print("Coloration valide :", coloration_valide(C1, graphe))

C2 = [0, 0, 1]
print("Couleurs utilisees :", nb_couleurs(C2))
print("Nombre de conflits :", nb_conflits(C2, graphe))
print("Coloration valide :", coloration_valide(C2, graphe))