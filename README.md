# La Juste Conso contre l'IA

Projet réalisé à La Plateforme, pour s'initier au machine learning. Le but est d'entraîner l'IA à prédire la consommation d'une voiture à partir de ses caractéristiques.

---

## Structure du dépôt

- `voitures.csv` : Dataset de 392 voitures (fichier nettoyé par rapport à celui fourni en cours)
- `notebook.ipynb` : Notebook d'explications pas à pas (lecture des données, recherches à la main, automatisation, library scikit-learn).
- `game.py` : Jeu en console pour montrer le résultat de l'entraînement.

---

## Installation

1. **Cloner le dépôt** et accéder au dossier du projet :
   ```bash
   git clone https://github.com/bhecil/juste_conso.git
   cd juste_conso
   ```

2. **Installer `python3-venv`** (Debian / Ubuntu) :
   ```bash
   sudo apt update && sudo apt install python3-venv
   ```

3. **Créer et activer l'environnement virtuel** :
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. **Installer les dépendances** :
   ```bash
   pip install pandas matplotlib scikit-learn
   ```

---

## Lancer le jeu

Activez l'environenemt virtuel puis **lancez le jeu** :

```bash
source .venv/bin/activate
python game.py
```

Le programme tire 5 voitures au hasard parmi les données de test : proposez votre estimation de consommation et tentez de battre l'IA.

---

## Ce que j'ai compris de l'IA

> L'IA permet de prédire un résultat (ici la consommation d'une voiture) en fonction de variables (le poids, la puissance etc). À la différence d'un algorithme qui renvoie simplement une valeur en fonction de l'input, l'IA apprend d'abord avec une partie des données, afin de générer un modèle de donnée permettant de prédire le résultat pour des voitures jamais étudiées.

> Dans ce projet, on utilise la Régression Linéaire parce qu'il existe une relation linéaire (y = ax + b) avec laquelle on peut approximer les données, comme le montrent les graphs de visualisation.
