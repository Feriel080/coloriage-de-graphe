from dataclasses import dataclass
from typing import Dict, Iterable, List

@dataclass
class Graphe:
    """Representation d'un graphe non oriente par liste d'adjacence."""

    adjacence: Dict[str, List[str]]

    def __iter__(self) -> Iterable:
        """Parcours des sommets du graphe."""
        return iter(self.adjacence)

    def __getitem__(self, sommet):
        """Retourne les voisins du sommet."""
        return self.adjacence[sommet]