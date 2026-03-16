# AGAA10 - Ensemble Dominant Connecté : Implémentation et Analyse | Connected Dominating Set Algorithm

Implémentation de l'algorithme glouton en deux phases pour les Ensembles Dominants Connectés (CDS) dans les graphes de disques unitaires, basée sur :

> Li, Thai, Wang, Yi, Wan & Du, *« On greedy construction of connected dominating sets in wireless networks »*, **Wireless Communications and Mobile Computing**, vol. 5, n° 6, pp. 665-677, 2005.

---

## 📋 Description du Projet

### Objectif
Implémenter et analyser expérimentalement l'algorithme glouton de **Li et al. (2005)** pour la construction d'ensembles dominants connectés dans les graphes de disques unitaires (UDG). Cet algorithme est fondamental en:
- Couches de routage pour réseaux sans fil (WSN)
- Communications ad hoc
- Sélection de tête de cluster en réseaux mobiles

### Algorithme : Approche en Deux Phases

**Phase 1 : Construction d'un ensemble dominant glouton**
- Sélectionne itérativement les nœuds ayant le plus de voisins non-dominés
- Utilise une file de priorité (max-heap) avec suppression différée pour efficacité O(n log n)
- Marque trois états de sommet : BLANC (indominé) → GRIS (dominateur) → NOIR (dominé)

**Phase 2 : Connectivité via nœuds de Steiner**
- Identifie les composantes connectées de l'ensemble dominant (Phase 1)
- Relie les composantes en insérant des nœuds de Steiner (non-dominateurs)
- Utilise une recherche BFS multi-source pour trouver les chemins les plus courts

### Configuration Expérimentale

La validation comprend **480 instances** générées aléatoirement selon ce paramétrage:

| Paramètre                | Valeurs |
|--------------------------|---------|
| **Nombre de nœuds** (n)  | 50, 100, 200, 500 |
| **Degré moyen** (avg_deg)| 5, 10, 15, 20 |
| **Instances par config** | 30 (exécutions indépendantes) |

**Total : 4 × 4 × 30 = 480 expérimentations**

---

## ⚙️ Installation et Dépendances

### Prérequis
- **Python 3.8+** (avec pip)
- **networkx** : gestion de graphes
- **matplotlib** : génération de visualisations et graphiques

### Installation

1. Clonez le repository :
```bash
git clone https://github.com/username/AGAA10-Rapport-CDS
cd AGAA10-Rapport-CDS
```

2. Installez les dépendances :
```bash
pip install networkx matplotlib
```

3. Vérifiez l'installation en testant les modules :
```bash
python src/udg.py
python src/cds_greedy.py
```

---

## 📁 Structure du Projet

```
AGAA10-Rapport-CDS-main/
│
├── rapport.tex                 # Document LaTeX du rapport (français)
├── page_de_garde.tex           # Page de garde
├── Makefile                    # Automatisation compilation LaTeX + Python
├── run.bat                     # Script Windows pour exécution rapide
├── README.md                   # Ce fichier
│
└── src/
    ├── udg.py                  # Génération/I-O des graphes de disques unitaires
    ├── cds_greedy.py           # Algorithme CDS deux phases (Li et al.)
    ├── run.py                  # Suite de benchmarks et génération de graphiques
    ├── visualization.py        # Rendu graphique UDG + CDS surlignés
    │
    ├── test_instances/         # Instances de test pré-générées
    │   ├── instance_small.json  # 50 nœuds, deg_moy ≈ 10
    │   └── instance_medium.json # 200 nœuds, deg_moy ≈ 10
    │
    ├── figures/                # Graphiques générés (plots Matplotlib)
    │   └── (généré après exécution d'expériences)
    │
    └── results/                # Fichiers CSV avec métriques d'expériences
        └── summary.csv         # Résumé agrégé de tous les 480 runs
```

---

## 🚀 Guide d'Utilisation

### 1. Visualiser un graphique avec son CDS

```bash
make visualize
```

Charge l'instance test petite (50 nœuds), calcule le CDS, enregistre dans `src/figures/udg_cds.pdf` et affiche interactivement.

**Alternative directe :**
```bash
cd src
python visualization.py test_instances/instance_small.json figures/my_graph.png
```

### 2. Lancer les expériences complètes (480 instances)

```bash
make benchmark
```

**Exécution directe :**
```bash
cd src
python run.py
```

**Sortie :** Génère:
- Graphiques comparatifs pour chaque combinaison (n, deg_moy)
- Fichier CSV agrégé : `results/summary.csv`
- Temps de calcul total (Phase 1 + Phase 2)

### 3. Tester l'algorithme CDS

```bash
cd src
python cds_greedy.py  # Test sur instance aléatoire 100 nœuds
```

**Sortie attendue :**
```
n=100, |CDS|=34, valid=True
```

### 4. Générer le rapport PDF

```bash
make pdf
```

Compile `rapport.tex` en PDF avec pdflatex (nécessite TeX/MiKTeX installé).

---

## 📊 Résultats Expérimentaux

### Métriques Collectées

Pour chaque expérience (instance n, deg_moy):

| Métrique | Description |
|----------|-------------|
| **\|CDS\|** | Taille de l'ensemble dominant connecté |
| **\|DS\|** | Taille de l'ensemble dominant (Phase 1) |
| **\|Steiner\|** | Nombre de nœuds de Steiner ajoutés (Phase 2) |
| **Temps Phase 1** | Temps pour construction ensemble dominant (ms) |
| **Temps Phase 2** | Temps pour connexion composantes (ms) |
| **Temps Total** | Phase 1 + Phase 2 (ms) |
| **Validité** | Vérification domination + connectivité |

### Interprétation des Résultats

Les résultats sont stockés dans [results/summary.csv](results/summary.csv) avec:
- **Colonnes** : n, avg_degree, cds_size, ds_size, steiner_count, time_phase1, time_phase2, time_total
- **Lignes** : Moyenne et écart-type sur 30 exécutions par configuration

**Observations clés :**
- La taille relative du CDS croît avec le nombre de nœuds
- L'impact de Steiner (Phase 2) augmente avec la fragmentation
- Le temps de calcul reste polynomial même pour n=500

### Génération de Graphiques

Exécutez `run.py` pour générer automatiquement des visualisations dans `src/figures/`:
- Graphiques taille vs. n (par degré moyen)
- Graphiques temps vs. n
- Comparaisons Phase 1 vs. Phase 2
- Distribution des tailles de CDS

---

## 🔍 Détails d'Implémentation

### Modules Principaux

#### `udg.py` - Génération et I/O des UDG
- **`generate_points(n, seed)`** : Génère n points uniformément aléatoires [0,1)²
- **`build_udg(points, radius=1.0)`** : Construit graphe de disques unitaires
- **`is_connected(graph)`** : Vérifie connexité via BFS
- **`generate_connected_udg(n, avg_degree, seed)`** : Génère UDG connexe
- **`save_instance()`, `load_instance()`** : Sérialisation JSON

#### `cds_greedy.py` - Algorithme CDS (Li et al.)
- **`greedy_dominating_set(graph)`** : Phase 1 glouton (max-heap)
- **`connected_components(graph, subset)`** : Extrait composantes
- **`connect_dominating_set(graph, ds)`** : Phase 2 (nœuds de Steiner)
- **`bfs_shortest_path()`** : Recherche multi-source pour connexion
- **`is_dominating()`, `is_connected_set()`, `verify_cds()`** : Validation

#### `run.py` - Orchestration d'Expériences
- **`run_single()`** : Exécute une instance
- **`run_experiments()`** : 480 instances complètes
- **`aggregate()`** : Agrège résultats, calcule moyennes/écarts-types

#### `visualization.py` - Rendu Graphique
- **`draw_udg_cds()`** : Affiche UDG avec dominating set surlignés (en rouge)
- Utilise matplotlib avec couches (background edges → nodes → highlights)

---

## 📝 Références & Citations

**Article Principal :**
- Li, X., Thai, M., Wang, Y., Wan, P.-J., & Du, D.-Z. (2005). On greedy construction of connected dominating sets in wireless networks. *Wireless Communications and Mobile Computing*, 5(6), 665-677.

**Domaines Connexes :**
- Graphes de disques unitaires (computational geometry)
- Algorithmes gloutons (approximation algorithms)
- Réseaux ad hoc sans fil (wireless networks)
- Problèmes NP-difficiles (dominating set variants)

---

## 💡 Notes & Limitations

### Points Techniques
- L'algorithme est **O(n² log n)** en Phase 1 (max-heap sur n nœuds, jusqu'à n² paires)
- Phase 2 est **O(n + m)** où m = nombre d'arêtes
- Les résultats sont **non-optimaux** en général (NP-difficile) mais bon ratio d'approximation

### Paramètres pour Reproduction
- Graine aléatoire déterministe pour reproductibilité
- Rayon fixe = 1.0 (normalisé) pour tous les UDGs
- Connectivité garantie via boucle de génération

---

## 📞 Questions & Support

Pour toute question ou amélioration, consultez:
- [rapport.tex](rapport.tex) pour théorie détaillée
- Commentaires détaillés dans chaque fichier source
- Docstrings des fonctions Python

---

## 📄 Licence & Attribution

Ce projet est fourni à titre éducatif dans le cadre du cours AGAA10. 
Reconnaître l'algorithme original : **Li et al. (2005)**
```

### 2. Run full experiments

From the project root folder:

```
make run
```

This runs the algorithm on random UDG instances with varying sizes
(n = 50, 100, 200, 500) and densities (avg_degree = 5, 10, 15, 20),
30 runs each. It produces:

- `src/results/summary.csv` - raw numerical results
- `src/figures/cds_size.pdf` - CDS size vs. number of nodes
- `src/figures/exec_time.pdf` - execution time vs. number of nodes
- `src/figures/approx_ratio.pdf` - Steiner overhead vs. average degree

### Windows alternative (run.bat)

If `make` is not available, use `run.bat` from the project root:

```
run.bat run   # Full benchmarks + plots
run.bat visualize     # Visualize CDS on the small instance
```

## Instance File Format

Test instances are stored as JSON:

```json
{
  "n": 50,
  "points": [[x1, y1], [x2, y2], ...],
  "edges": [[0, 3], [1, 5], ...]
}
```

- `n`: number of nodes
- `points`: 2D coordinates of each node
- `edges`: list of undirected edges (pairs of node indices)
