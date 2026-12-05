import random
from typing import List, Sequence
from Graph import Graphe
from colorama import Fore, Style


def construire_graphe() -> Graphe:
    """Construit le graphe d'adjacence."""

    sommets = [
        "Algerie", "Angola", "Benin", "Botswana", "Burkina Faso",
        "Burundi", "Cameroun", "Cap-Vert", "Centrafrique", "Comores",
        "Congo", "Cote d'Ivoire", "Djibouti", "Egypte", "Erythree",
        "Eswatini", "Ethiopie", "Gabon", "Gambie", "Ghana",
        "Guinee", "Guinee-Bissau", "Guinee equatoriale", "Kenya",
        "Lesotho", "Liberia", "Libye", "Madagascar", "Malawi",
        "Mali", "Maroc", "Mauritanie", "Mozambique", "Namibie",
        "Niger", "Nigeria", "Ouganda", "RD Congo", "Rwanda",
        "Sao Tome-et-Principe", "Senegal", "Sierra Leone", "Somalie",
        "Soudan", "Soudan du Sud", "Tanzanie", "Tchad", "Togo",
        "Tunisie", "Zambie", "Zimbabwe", "Afrique du Sud",
        "Ethiopie", "Ghana", "Sahara occidental",
    ]

    aretes = [
        ('Congo', 'RD Congo'), ('Afrique du Sud', 'Eswatini'),
        ('Guinee-Bissau', 'Senegal'), ('Tanzanie', 'Zambie'),
        ('Afrique du Sud', 'Namibie'), ('Burkina Faso', "Cote d'Ivoire"),
        ('RD Congo', 'Zambie'), ('Burundi', 'Rwanda'),
        ('Benin', 'Burkina Faso'), ('Malawi', 'Zambie'),
        ('Cameroun', 'Guinee equatoriale'), ('Afrique du Sud', 'Mozambique'),
        ('RD Congo', 'Soudan du Sud'), ('Centrafrique', 'Soudan'),
        ('Ethiopie', 'Soudan du Sud'), ('Algerie', 'Maroc'),
        ('Guinee', 'Senegal'), ('Erythree', 'Ethiopie'),
        ('Mauritanie', 'Senegal'), ('Benin', 'Togo'), ('Egypte', 'Libye'),
        ('Malawi', 'Tanzanie'), ('Ethiopie', 'Kenya'), ('Kenya', 'Soudan du Sud'),
        ('Mali', 'Senegal'), ('Afrique du Sud', 'Zimbabwe'),
        ('Angola', 'Congo'), ('Angola', 'Namibie'), ('Niger', 'Nigeria'),
        ('Botswana', 'Zimbabwe'), ('Ethiopie', 'Soudan'), ('Botswana', 'Zambie'),
        ("Cote d'Ivoire", 'Ghana'), ('Ethiopie', 'Somalie'), ('Kenya', 'Ouganda'),
        ('Algerie', 'Sahara occidental'), ('Soudan', 'Soudan du Sud'),
        ('Botswana', 'Namibie'), ('Algerie', 'Libye'),
        ('Soudan', 'Tchad'), ('Cameroun', 'Nigeria'),
        ('Libye', 'Tunisie'), ('Centrafrique', 'Congo'),
        ('Ouganda', 'Tanzanie'), ('Burkina Faso', 'Togo'),
        ('Algerie', 'Tunisie'), ('Liberia', 'Sierra Leone'), ('Angola', 'Zambie'),
        ('Cameroun', 'Congo'), ('Egypte', 'Soudan'), ('Ouganda', 'RD Congo'),
        ('Burkina Faso', 'Ghana'), ('Libye', 'Tchad'), ('Cameroun', 'Gabon'),
        ('Mozambique', 'Zimbabwe'), ('Algerie', 'Niger'), ('Benin', 'Niger'),
        ('Burkina Faso', 'Niger'), ('Mozambique', 'Zambie'), ('Burundi', 'Tanzanie'),
        ('Afrique du Sud', 'Lesotho'), ('Eswatini', 'Mozambique'),
        ('Mauritanie', 'Sahara occidental'), ('Afrique du Sud', 'Botswana'),
        ('Burundi', 'RD Congo'), ('Angola', 'RD Congo'), ('Djibouti', 'Somalie'),
        ('Libye', 'Soudan'), ('Ouganda', 'Soudan du Sud'), ('Niger', 'Tchad'),
        ('Nigeria', 'Tchad'), ('Congo', 'Gabon'), ('Kenya', 'Somalie'),
        ('RD Congo', 'Rwanda'), ('Algerie', 'Mali'), ('Mozambique', 'Tanzanie'),
        ("Cote d'Ivoire", 'Guinee'), ('Gabon', 'Guinee equatoriale'), ('Centrafrique', 'Tchad'),
        ('Djibouti', 'Erythree'), ('Libye', 'Niger'), ("Cote d'Ivoire", 'Mali'),
        ('Maroc', 'Sahara occidental'), ('Cameroun', 'Tchad'), ('Guinee', 'Liberia'),
        ('Guinee', 'Sierra Leone'), ('Ghana', 'Togo'), ('Centrafrique', 'RD Congo'),
        ('Djibouti', 'Ethiopie'), ('Gambie', 'Senegal'), ('Mali', 'Niger'), ('Benin', 'Nigeria'),
        ("Cote d'Ivoire", 'Liberia'), ('RD Congo', 'Tanzanie'), ('Cameroun', 'Centrafrique'),
        ('Guinee', 'Mali'), ('Guinee', 'Guinee-Bissau'), ('Ouganda', 'Rwanda'),
        ('Burkina Faso', 'Mali'), ('Malawi', 'Mozambique'), ('Erythree', 'Soudan'),
        ('Algerie', 'Mauritanie'), ('Centrafrique', 'Soudan du Sud'), ('Zambie', 'Zimbabwe'),
        ('Rwanda', 'Tanzanie'), ('Namibie', 'Zambie'), ('Mali', 'Mauritanie'), ('Kenya', 'Tanzanie')
    ]
    adjacence = {sommet: [] for sommet in sommets}
    for a, b in aretes:
        if b not in adjacence[a]:
            adjacence[a].append(b)
        if a not in adjacence[b]:
            adjacence[b].append(a)
    return Graphe(adjacence=adjacence)


def nb_conflits(C: Sequence[int], E) -> int:
    """Retourne le nombre d'arêtes dont les deux extremites ont meme couleur."""

    if len(C) == 0:
        return 0

    aretes = E.obtenir_aretes()
    sommets = list(E.adjacence)
    indices = {sommet: i for i, sommet in enumerate(sommets)}
    return sum(
        1 for a, b in aretes
        if C[indices[a]] == C[indices[b]]
    )

def nb_couleurs(C: Sequence[int]) -> int:
    """Retourne le nombre de couleurs distinctes utilisees (K(C))."""

    return len(set(C))

def coloration_valide(C: Sequence[int], E) -> bool:
    aretes = E.obtenir_aretes()
    sommets = list(E.adjacence)
    indices = {sommet: i for i, sommet in enumerate(sommets)}
    if len(C) != len(sommets):
        return False
    return all(C[indices[a]] != C[indices[b]] for a, b in aretes)


#--------------------- Fonctions appartenant à algorithme genetique -----------------------
def generer_population(N: int, n: int, Kmax: int) -> List[List[int]]:
    """Genere N chromosomes aleatoires de longueur n."""

    if N < 1:
        raise ValueError("N doit être strictement positif.")
    if n < 0:
        raise ValueError("n ne peut pas être négatif.")
    if Kmax < 1:
        raise ValueError("Kmax doit être strictement positif.")

    return [
        [random.randrange(Kmax) for _ in range(n)]
        for _ in range(N)
    ]

# Fonction objectif
def evaluer(C: Sequence[int], E, lam: float) -> float:
    """f(C) = K(C) + lambda * conflits(C)."""

    if lam < 0 or lam <= nb_couleurs(C):
        raise ValueError("lambda doit être positif suffisamment elevée (lambda > Kmax).")
    return float(nb_couleurs(C) + lam * nb_conflits(C, E))

def affichage_population_initiale(
    population: Sequence[Sequence[int]],
    E,
    lam: float,
) -> None:

    for i, individu in enumerate(population, start=1):
        print(
            f"{Fore.GREEN}Individu {i}: nombre de couleurs={Style.RESET_ALL}{nb_couleurs(individu)}, "
            f"{Fore.RED}nombre de conflits={Style.RESET_ALL}{nb_conflits(individu, E)}, "
            f"{Fore.BLUE}fitness={Style.RESET_ALL}{evaluer(individu, E, lam):.3f}"
        )
