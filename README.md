# Coloration de graphe par algorithme génétique

Ce projet cherche une coloration valide d’un graphe en minimisant le nombre de couleurs. Une coloration est valide lorsque deux sommets adjacents ont des couleurs différentes.

## Installation

Depuis la racine du projet, créez et activez un environnement virtuel, puis installez les dépendances :

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Si l’activation de l’environnement virtuel est indisponible, utilisez directement son interpréteur, par exemple :

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Exécution

Lancez une exécution de l’algorithme génétique sur le graphe :

```powershell
python teste_ga.py
```

Pour lancer les expériences comparant les paramètres et les opérateurs :

```powershell
python experiments.py
```

Les résultats des expériences sont enregistrés dans `instances/` et les graphiques dans `figures/`. Par défaut, si les résultats `instances/tableau_Kmax.csv` existent déjà, le script réutilise les résultats enregistrés. Pour recalculer toutes les expériences, définissez `RECALCULER = True` dans `experiments.py`, puis relancez la commande.

## Vérification

Exécutez les vérifications simples des fonctions et de l’algorithme avec :

```powershell
python teste_func.py
python teste_ga.py
```
