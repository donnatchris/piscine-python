# Python 2 — Leçon de synthèse

**École 42 · Piscine Python for Data Science · DataTable**

Cette leçon présente les connaissances nécessaires aux quatre exercices du
[sujet fourni, version 2.0](en.subject.pdf), dans la continuité de la
[leçon de Python 1](../../python1/docs/lesson.md). Elle décrit les concepts,
les bibliothèques et leurs principales fonctions ou classes.

Chaque chapitre donne les notions à étudier et les outils à comprendre pour
aborder un exercice. Les exemples courts illustrent une propriété générale
sur des données indépendantes du sujet. Les algorithmes, les implémentations
et les résultats des exercices restent à construire par l'apprenant.

## Sommaire

1. [Parcours et règles du projet](#1-parcours-et-règles-du-projet)
2. [Bibliothèques et environnement](#2-bibliothèques-et-environnement)
3. [Bases communes : les tables pandas](#3-bases-communes--les-tables-pandas)
4. [Fichiers CSV, chargement et contrat — ex00](#4-fichiers-csv-chargement-et-contrat--ex00)
5. [Sélection, indexation et organisation des données](#5-sélection-indexation-et-organisation-des-données)
6. [Séries temporelles et affichage — ex01](#6-séries-temporelles-et-affichage--ex01)
7. [Conversions, unités et comparaison — ex02](#7-conversions-unités-et-comparaison--ex02)
8. [Rapprocher deux tables et lire un nuage de points — ex03](#8-rapprocher-deux-tables-et-lire-un-nuage-de-points--ex03)
9. [Axes, graduations et lisibilité](#9-axes-graduations-et-lisibilité)
10. [Erreurs, documentation et vérifications](#10-erreurs-documentation-et-vérifications)
11. [Révision et vocabulaire](#11-révision-et-vocabulaire)
12. [Documentation de référence](#12-documentation-de-référence)

## 1. Parcours et règles du projet

### Ce que chaque exercice mobilise

| Exercice | Fichiers à rendre | Concepts à étudier |
|---|---|---|
| `ex00` | `load_csv.py` | Lecture CSV, dimensions d'une table, retour de fonction et erreurs |
| `ex01` | `load_csv.py`, `aff_life.py` | Sélection d'un pays, années, valeurs numériques et courbe temporelle |
| `ex02` | `load_csv.py`, `aff_pop.py` | Comparaison de deux pays, conversions d'unités, période et légende |
| `ex03` | `load_csv.py`, `projection_life.py` | Rapprochement de deux jeux de données, année commune et nuage de points |

pandas et Matplotlib forment un choix cohérent pour ce module. Le sujet
permet aussi d'autres bibliothèques de manipulation de données et de
visualisation, dont Seaborn pour les graphiques. Les outils présentés ici
sont une sélection pédagogique, pas une obligation de tous les employer.

### Règles communes

Le sujet demande Python **3.10 ou supérieur**, des imports explicites et
l'absence de variables globales. Les imports avec `*` sont interdits.
Il demande également :

- Une logique placée dans des fonctions et un `main()` pour chaque programme.
- Une garde `if __name__ == "__main__":` pour lancer ce point d'entrée.
- Une docstring pour toutes les fonctions, y compris `main()`.
- Une gestion des erreurs évitant les exceptions non interceptées.
- Un code respectant les règles contrôlées avec Flake8.

Les imports et définitions de fonctions restent au niveau du module ; les
chargements, calculs et affichages se placent dans les fonctions. Importer
un module ne doit pas charger automatiquement un fichier ou ouvrir une figure.
Les dépendances doivent être disponibles avant l'évaluation, qui porte sur
les fichiers rendus dans le dépôt Git.

### Exigences particulières à retenir

| Exercice | Données et contraintes du sujet |
|---|---|
| `ex00` | Prendre un chemin, afficher les dimensions, retourner le jeu de données ; retourner `None` en cas d'échec de chargement |
| `ex01` | Réutiliser le chargement sur `life_expectancy_years.csv` ; représenter le pays du campus avec un titre et un intitulé pour chaque axe |
| `ex02` | Utiliser `population_total.csv` ; comparer le pays du campus à un autre pays, de 1800 à 2050 inclus, avec titre, intitulés d'axes et légende des courbes |
| `ex03` | Utiliser `income_per_person_gdppercapita_ppp_inflation_adjusted.csv` et `life_expectancy_years.csv` ; étudier les pays pour l'année 1900, avec titre, intitulés d'axes et légende du tracé |

Dans le sujet, « legend for each axis » désigne les textes expliquant les
axes. Dans Matplotlib, cela correspond aux *labels* des axes ; la méthode
`legend()` identifie les séries tracées. Ce sont deux éléments distincts.

L'exemple d'ex03 est un nuage de points avec un axe horizontal logarithmique.
Cette échelle se voit sur la figure, page numérotée 8 ; le texte ne l'énonce
pas comme une obligation séparée. Le titre y indique l'année étudiée. Le mot
« projection » ne demande pas de construire un modèle prédictif : les exercices
exploitent les valeurs déjà présentes dans les fichiers.

Le sujet reste la référence pour les noms, signatures et sorties attendues.
Les formats de fichiers, les choix de nettoyage et les options esthétiques
doivent être distingués des exigences explicites.

## 2. Bibliothèques et environnement

### Le rôle des outils

| Outil | Import courant | Rôle |
|---|---|---|
| pandas | `import pandas as pd` | Lire, inspecter, sélectionner et rapprocher des données tabulaires |
| Matplotlib | `import matplotlib.pyplot as plt` | Construire des courbes, nuages de points et axes |
| NumPy | `import numpy as np` | Compléter les traitements numériques, par exemple vérifier les valeurs finies |
| `pathlib` | `from pathlib import Path` | Manipuler les chemins ; bibliothèque standard |
| Flake8 | Commande `python -m flake8` | Contrôler le style et certaines erreurs probables |

`pd`, `plt` et `np` sont des alias conventionnels, pas des mots réservés.
pandas utilise notamment NumPy, mais cela n'impose pas d'importer NumPy dans
chaque programme. On importe les outils utilisés. Seaborn peut compléter
Matplotlib ; il n'est pas nécessaire aux notions présentées dans cette leçon.

### Installer dans un environnement isolé

Depuis le dossier `python2/`, avec `venv` et `pip` disponibles :

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib flake8
```

Si `.venv` existe déjà, il suffit de l'activer. Un environnement virtuel isole
les dépendances du projet. `python -m pip` installe pour l'interpréteur désigné
par `python`. Le résolveur de pip choisit des versions compatibles avec cet
interpréteur ; le minimum Python du sujet n'implique pas que toutes les
versions récentes des bibliothèques prennent encore ce minimum en charge.
Voir la [documentation de `venv`](https://docs.python.org/3/library/venv.html).

Pour connaître l'interpréteur et les versions réellement utilisés :

```bash
python -c "import sys; print(sys.executable)"
python -c "import pandas, matplotlib; print(pandas.__version__, matplotlib.__version__)"
```

Dans VS Code, sélectionner ce même interpréteur avec **Python: Select
Interpreter**. L'activation d'un environnement dans un terminal et la
sélection utilisée par l'analyse du code sont deux réglages à vérifier.
Voir les [environnements Python dans VS Code](https://code.visualstudio.com/docs/python/environments).

### Lire une fiche d'API

Une **classe** définit un type d'objet, comme `pd.DataFrame`. Une **fonction**
est appelée dans un module, comme `pd.read_csv(...)`. Une **méthode** est
appelée sur un objet, comme `table.head()`. Un **attribut** expose une propriété,
comme `table.shape`, sans parenthèses.

Pour chaque outil, identifier les paramètres, le type du résultat et les
effets : lit-il un fichier ? Retourne-t-il une nouvelle table ? Modifie-t-il
une figure ? Affiche-t-il quelque chose sans retourner les données affichées ?

### Comment utiliser les exemples de la leçon

Les blocs Python sont des expériences courtes, à lancer séparément dans un
interpréteur ou un carnet. Ils peuvent montrer des instructions directement,
afin d'isoler une notion. Dans les fichiers rendus, placer ces traitements
dans des fonctions, documentées et appelées depuis `main()` si nécessaire.
Les blocs dépendant d'un exemple précédent le précisent.

## 3. Bases communes : les tables pandas

### `DataFrame`, `Series` et `Index`

Un `DataFrame` est une table à deux axes : lignes et colonnes. Une `Series`
est une structure à un axe, avec des étiquettes et des valeurs. Un `Index`
contient les étiquettes d'un axe. Contrairement à un tableau NumPy homogène,
une table pandas peut avoir un type différent pour chaque colonne.

```python
import pandas as pd

inventory = pd.DataFrame({
    "item": ["cahier", "stylo", "règle"],
    "quantity": [12, 40, 8],
    "price": [2.5, 1.2, 3.0],
})

print(inventory.shape)        # (3, 3).
print(inventory["quantity"])  # Une Series avec son index.
```

Le numéro affiché à gauche des lignes est ici un index créé automatiquement.
Ce n'est pas une colonne supplémentaire du tableau. La colonne `item`, elle,
fait partie des trois colonnes comptées par `shape`.
Voir les [structures de données pandas](https://pandas.pydata.org/docs/user_guide/dsintro.html).

### Inspecter avant de transformer

| Outil | Nature | Ce qu'il permet de connaître |
|---|---|---|
| `table.shape` | Attribut | Tuple `(nombre de lignes, nombre de colonnes)` |
| `table.ndim` | Attribut | Nombre d'axes : deux pour un `DataFrame` |
| `table.size` | Attribut | Nombre de cellules, valeurs manquantes comprises |
| `table.columns` | Attribut | Étiquettes des colonnes |
| `table.index` | Attribut | Étiquettes des lignes |
| `table.dtypes` | Attribut | Type associé à chaque colonne |
| `table.empty` | Attribut | Présence d'au moins un axe de longueur nulle |
| `len(table)` | Fonction Python | Nombre de lignes |
| `table.head(n)` / `table.tail(n)` | Méthodes | Premières ou dernières lignes |
| `table.info()` | Méthode | Afficher structure, types et informations de remplissage |
| `table.describe()` | Méthode | Produire un résumé statistique des colonnes retenues |

`info()` affiche un résumé et retourne `None` : `print(table.info())` ajoute
donc une ligne `None`. `describe()` retourne une table. Les points de suspension
de `print(table)` indiquent souvent un affichage abrégé, pas des données perdues.
Voir l'[introduction à pandas](https://pandas.pydata.org/docs/user_guide/10min.html).

### Un type par colonne, un sens par variable

Un `dtype` décrit le stockage, pas la signification. Un entier peut représenter
une quantité, un identifiant ou une année. Une colonne textuelle peut contenir
des noms, des nombres avec unités ou des erreurs de saisie.

Ne pas supposer que tout texte a le `dtype` `object` : pandas propose aussi
des types dédiés aux chaînes, dont les valeurs par défaut dépendent de la
version. Observer `dtypes` et le contenu avant de choisir une conversion.

Une ligne d'une table hétérogène peut produire une `Series` de type commun
large, même si certaines colonnes d'origine sont numériques. Le type d'une
sélection doit donc être examiné à son propre niveau.

### Valeurs manquantes

Une case absente n'est ni une mesure nulle, ni forcément une chaîne vide.
pandas utilise des marqueurs comme `NaN`, `pd.NA` ou `NaT`, selon le type.
Utiliser `isna()` ou `notna()` plutôt qu'une comparaison avec `NaN`.

```python
import pandas as pd

readings = pd.Series([18.5, None, 20.0], index=["A", "B", "C"])
print(readings.isna().tolist())  # [False, True, False].
print(readings.dropna())         # Conserve les étiquettes A et C.
```

| Outil | Rôle |
|---|---|
| `data.isna()` / `data.notna()` | Construire un masque de présence ou d'absence |
| `table.isna().sum()` | Compter les valeurs absentes par colonne |
| `table.dropna(subset=[...])` | Écarter les lignes incomplètes sur les colonnes indiquées |
| `data.fillna(value)` | Remplacer des valeurs absentes selon une règle choisie |
| `mask.any()` / `mask.all()` | Résumer un masque en une décision |

Une table remplie uniquement de valeurs manquantes n'est pas nécessairement
`empty`. Remplacer une absence par zéro ajoute une information qui n'était pas
dans le fichier. Toute suppression ou substitution doit être justifiée.
Voir la [gestion des données manquantes](https://pandas.pydata.org/docs/user_guide/missing_data.html).

## 4. Fichiers CSV, chargement et contrat — ex00

### Qu'est-ce qu'un CSV ?

Un CSV est un fichier texte organisé en enregistrements et champs, généralement
séparés par des virgules. Il peut comporter un en-tête donnant le nom des
colonnes. Certains fichiers utilisent un point-virgule ou un autre séparateur.
Les guillemets permettent notamment de conserver un séparateur dans un champ.

Exemple de contenu indépendant du projet :

```csv
product,stock,unit_price
"Carnet, petit format",15,3.50
Gomme,24,0.90
```

Un simple `line.split(",")` ne respecte pas toutes les règles de ce format.
Un parseur CSV interprète les séparateurs, les guillemets et les lignes.
La lecture des octets avec un encodage et l'interprétation des champs sont
deux opérations différentes, qui peuvent chacune échouer.

### La fonction `pd.read_csv()`

Avec les options habituelles, `pd.read_csv()` retourne un `DataFrame`.
Des options de lecture par morceaux changent ce comportement ; elles ne sont
pas nécessaires ici.

| Paramètre | Rôle à comprendre |
|---|---|
| `filepath_or_buffer` | Chemin ou objet contenant le texte à lire |
| `sep` | Séparateur des champs ; virgule par défaut |
| `header` | Ligne utilisée comme en-tête, ou absence d'en-tête |
| `index_col` | Colonne à utiliser comme index des lignes |
| `usecols` | Sous-ensemble de colonnes à charger |
| `dtype` | Types demandés pour les données |
| `encoding` | Encodage du texte, par exemple UTF-8 |
| `decimal` / `thousands` | Conventions des nombres décimaux et milliers |
| `na_values` / `keep_default_na` | Reconnaissance des valeurs manquantes |
| `on_bad_lines` | Politique sur certaines lignes mal formées |

Expérience sans fichier externe :

```python
from io import StringIO

import pandas as pd

text = StringIO("sensor;reading\nA;7,5\nB;8,2\n")
measurements = pd.read_csv(text, sep=";", decimal=",")
print(measurements.shape)              # (2, 2).
print(measurements["reading"].tolist())  # [7.5, 8.2].
```

Choisir des paramètres adaptés à un format connu diffère d'accepter
arbitrairement tous les formats. `on_bad_lines="skip"` peut cacher une perte
d'enregistrements. Ne pas l'utiliser pour transformer silencieusement un
échec attendu en chargement partiel.
Voir la [référence de `read_csv`](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html).

### Chargement réussi et données utilisables

Un parseur peut accepter un texte à une seule colonne : la lecture réussie
ne garantit pas que les données correspondent au besoin du programme.
Il faut distinguer plusieurs niveaux :

| Niveau | Question |
|---|---|
| Accès | Le chemin désigne-t-il une ressource lisible ? |
| Décodage | Les octets correspondent-ils à l'encodage attendu ? |
| Analyse CSV | Les champs et enregistrements sont-ils interprétables ? |
| Structure | Les colonnes nécessaires à l'analyse existent-elles ? |
| Sens | Les unités et les valeurs conviennent-elles au graphique ? |

Le chargeur générique n'a pas à imposer les colonnes d'un seul indicateur.
La présence d'un pays ou d'une année concerne aussi le programme qui exploite
les données. Le sujet impose de gérer les chemins et formats incorrects ;
il ne demande pas de refuser un fichier uniquement à cause de son extension.

### Chemins relatifs et dimensions

Un chemin relatif est interprété depuis le **répertoire de travail courant**,
pas automatiquement depuis le fichier Python. `Path.cwd()` permet de connaître
ce répertoire. `Path.exists()` ou `Path.is_file()` renseignent sur le chemin,
mais ne garantissent pas que la lecture suivante réussira.

Une colonne d'identifiants fait partie des dimensions tant qu'elle reste
une colonne. Après `set_index()`, elle peut devenir l'index et ne plus être
comptée parmi les colonnes. Une virgule finale dans un en-tête peut aussi
produire une colonne supplémentaire, parfois vide ou mal nommée.

Les dimensions doivent décrire l'objet effectivement chargé. Les chiffres
d'un exemple du sujet ne sont pas des constantes à afficher indépendamment
du contenu. Inspecter le fichier avant de décider qu'une colonne doit être
supprimée ; nettoyer les données est une opération distincte du chargement.

### Le contrat de retour

`pd.DataFrame | None` exprime deux issues possibles : une table ou l'absence
de résultat. Cette notation d'union est disponible depuis Python 3.10.
`Dataset` dans le sujet est un nom générique à adapter à la bibliothèque,
pas un type prédéfini de Python ou de pandas.

Afficher un message ne transmet pas la table à l'appelant. `print()` produit
un effet visible ; `return` transmet une valeur. L'appelant doit distinguer
l'échec avec `result is None` avant d'utiliser une méthode de table.
Écrire `if result:` sur un `DataFrame` provoque une ambiguïté de valeur de vérité.

### Questions pour vérifier sa compréhension

- Quelle différence y a-t-il entre fichier existant, CSV lisible et données adaptées ?
- Pourquoi le nombre de colonnes dépend-il du rôle choisi pour l'identifiant ?
- Comment expliquer un chargement réussi mais une table à une seule colonne ?
- Quel répertoire sert de base à un chemin relatif ?
- Pourquoi l'appelant doit-il connaître le contrat d'échec du chargeur ?

## 5. Sélection, indexation et organisation des données

### Sélectionner une colonne, une ligne ou une cellule

Avec la table `inventory` du chapitre 3 :

```python
print(inventory["price"])             # Series : une colonne.
print(inventory[["item", "price"]])   # DataFrame : deux colonnes.
print(inventory.iloc[0])              # Series : première ligne.
print(inventory.iloc[[0]])            # DataFrame : une ligne conservée.
print(inventory.loc[0, "price"])      # Une valeur : 2.5.
```

Les crochets imbriqués peuvent changer le type et la forme du résultat.
Une ligne unique n'est pas automatiquement une table à deux axes ; cela
dépend de la façon de la sélectionner.

### `.loc` et `.iloc`

| Outil | Mode de sélection | Particularité |
|---|---|---|
| `.loc[rows, columns]` | Étiquettes ou masque booléen | Les bornes d'un slice d'étiquettes sont incluses quand elles existent |
| `.iloc[rows, columns]` | Positions entières | La borne finale d'un slice est exclue, comme en Python |
| `.at[row, column]` | Étiquettes | Accès à une cellule, avec des étiquettes uniques |
| `.iat[row, column]` | Positions | Accès à une cellule |
| `.set_index(column)` | Choix d'une clé de lignes | Retourne une table avec un autre index par défaut |
| `.reset_index()` | Réorganisation de l'index | Permet notamment de remettre l'index en colonne |

Une étiquette numérique n'est pas forcément une position. Un index peut
contenir les étiquettes `10`, `20`, `30` : `.loc[20]` cherche l'étiquette `20`,
alors que `.iloc[1]` cherche la deuxième ligne.

Les slices avec `.loc` suivent l'organisation de l'index : ils ne remplacent
pas un filtre numérique sur des étiquettes non triées. L'unicité et l'ordre
des étiquettes doivent être compris avant d'utiliser une sélection.
Voir l'[indexation pandas](https://pandas.pydata.org/docs/user_guide/indexing.html).

### Masques booléens

Un masque exprime une condition pour chaque ligne. Sur une table `inventory`
construite au chapitre 3 :

```python
mask = (inventory["quantity"] >= 10) & (inventory["price"] < 3)
print(inventory.loc[mask, ["item", "quantity"]])
```

`&` et `|` combinent les conditions élément par élément ; `and` et `or`
attendent une décision globale. Les parenthèses autour de chaque comparaison
sont nécessaires pour exprimer les priorités souhaitées. Un masque doit
correspondre aux lignes de la table à laquelle on l'applique.

Une recherche peut donner zéro, une ou plusieurs lignes. Appeler `.iloc[0]`
sans contrôler le résultat suppose à la fois qu'une ligne existe et que
la première suffit. Cette hypothèse doit être justifiée par les données.

Une comparaison textuelle exacte distingue majuscules, accents et espaces.
Le nom utilisé dans un fichier peut aussi être en anglais. Observer les
identifiants présents avant de chercher une entité évite de confondre un
problème d'orthographe avec une absence de données. Une normalisation des
noms doit être cohérente entre les tables et préserver leur identité.

### Étiquettes textuelles et années numériques

Un en-tête CSV tel que `2022` devient généralement l'étiquette textuelle
`"2022"`. La sélection `table["2022"]` et la sélection `table[2022]` ne
demandent donc pas la même colonne.

Une année utilisée comme coordonnée doit représenter un nombre ou une date,
pas seulement une catégorie textuelle. Convertir toutes les étiquettes sans
les inspecter échoue si certaines désignent une entité ou une colonne parasite.

L'ordre textuel n'est pas l'ordre numérique en général : `"10"` se place
avant `"2"` dans un tri lexical. Un tri des années doit conserver l'association
entre chaque année et sa mesure ; trier séparément les deux collections
détruit cette correspondance.

### Format large et format long

| Organisation | Exemple de colonnes | Interprétation d'une ligne |
|---|---|---|
| Format large | `site`, `2021`, `2022`, `2023` | Un site et ses mesures sur plusieurs années |
| Format long | `site`, `year`, `reading` | Une mesure d'un site pour une année |

Les fichiers du module utilisent des années dans les en-têtes. Une ligne
décrit alors une entité sur plusieurs dates ; une colonne annuelle décrit
plusieurs entités à une date. Ces deux directions répondent à des questions
différentes.

`DataFrame.melt()` peut transformer des colonnes de mesures en lignes.
La transposition `.T` échange les axes, sans produire à elle seule un format
long ni garantir une bonne conversion des types. Ces outils sont facultatifs ;
comprendre l'organisation est plus important que multiplier les transformations.
Voir la [restructuration des tables](https://pandas.pydata.org/docs/user_guide/reshaping.html).

### Mutation et conversion vers d'autres structures

| Outil | Rôle à comprendre |
|---|---|
| `data.copy()` | Demander une copie pour travailler sur un objet distinct |
| `table.loc[mask, "column"] = value` | Affecter explicitement dans la table ciblée |
| `series.to_list()` | Obtenir une liste de valeurs, sans les étiquettes |
| `data.to_numpy()` | Obtenir une représentation NumPy sans les étiquettes |
| `table.sort_values(column)` | Trier selon les valeurs d'une colonne |
| `data.sort_index()` | Trier selon les étiquettes de l'index |

Préférer une affectation explicite avec `.loc` aux affectations chaînées
comme `table[mask]["column"] = value`, qui ne mettent pas correctement à jour
la table source sous pandas 3. Le partage mémoire et les copies dépendent
aussi de la version et du mode *Copy-on-Write*. Ne pas transposer directement
les règles des vues NumPy aux sélections pandas.

Retirer les étiquettes avec `to_numpy()` peut faciliter un tracé, mais fait
perdre la clé permettant de vérifier les associations. Effectuer les contrôles
de correspondance tant que cette information reste disponible.
Voir le [guide Copy-on-Write](https://pandas.pydata.org/docs/user_guide/migration.html#copy-on-write).

### Questions pour vérifier sa compréhension

- Pourquoi `table["x"]` et `table[["x"]]` ne donnent-ils pas le même objet ?
- Quelle différence y a-t-il entre étiquette et position ?
- Que faut-il contrôler avant d'extraire la première ligne d'un résultat ?
- Pourquoi l'ordre des valeurs doit-il suivre celui des années ?
- Quelles informations disparaissent lors du passage à un tableau NumPy ?

## 6. Séries temporelles et affichage — ex01

### Une série temporelle

Une série temporelle associe une mesure à chaque instant. Dans ce module,
les années peuvent être représentées par des entiers : une conversion en
objets de date n'est pas nécessaire pour représenter simplement des années.

Il faut distinguer trois informations : les dates, les mesures et l'identité
de la série. Un nom de pays n'est pas une coordonnée temporelle ; une colonne
d'identifiants ne doit pas devenir une mesure par accident.

Pour des collections 1D `x` et `y`, le point d'indice `i` associe `x[i]` à
`y[i]`. Une longueur égale est nécessaire, mais ne prouve pas que les couples
correspondent aux mêmes observations. Une courbe relie les points dans
l'ordre fourni ; Matplotlib ne trie pas automatiquement le temps.

### `Figure`, `Axes` et `Axis`

| Objet | Rôle |
|---|---|
| `Figure` | Figure complète, qui peut contenir plusieurs zones de tracé |
| `Axes` | Une zone de tracé avec données, titre et annotations |
| `Axis` | Un axe horizontal ou vertical avec graduations et étiquettes |

`plt.subplots()` retourne usuellement `fig, ax` pour une figure à un seul
tracé. L'interface avec un objet `Axes` rend explicite la zone que l'on
configure. `pyplot` propose aussi des fonctions agissant sur le tracé courant.
Voir le [guide de démarrage Matplotlib](https://matplotlib.org/stable/users/explain/quick_start.html).

### Construire une courbe sur des données simples

Exemple indépendant : une température mesurée à trois instants.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([0, 2, 5], [18, 21, 20], marker="o")
ax.set_title("Température dans une salle")
ax.set_xlabel("Temps écoulé (h)")
ax.set_ylabel("Température (°C)")
plt.show()
```

Les écarts horizontaux correspondent ici aux durées : deux heures, puis
trois heures. Avec des chaînes, Matplotlib peut traiter les instants comme
des catégories équidistantes. Un affichage visuellement régulier peut donc
masquer une erreur de type des coordonnées.

### Méthodes et paramètres à connaître

| Outil | Rôle |
|---|---|
| `ax.plot(x, y, ...)` | Tracer une ou plusieurs lignes à partir des coordonnées |
| `color`, `linestyle`, `linewidth` | Régler couleur, style et épaisseur |
| `marker` | Choisir un symbole pour les observations |
| `label` | Donner une identité à la série pour une légende |
| `ax.set_title(text)` | Définir le titre |
| `ax.set_xlabel(text)` / `ax.set_ylabel(text)` | Nommer les axes et leurs unités |
| `ax.grid(...)` | Ajouter une grille de lecture |
| `plt.show()` | Afficher les figures avec le moteur graphique disponible |
| `plt.close(fig)` | Fermer une figure et libérer ses ressources |

`plot()` retourne des objets de tracé ; il ne retourne pas le jeu de données.
Une ligne entre deux observations est une convention visuelle, pas une preuve
que toutes les valeurs intermédiaires ont été mesurées. Des valeurs manquantes
peuvent interrompre une courbe ; les supprimer peut au contraire relier les
points restants au-dessus d'une période sans mesures.
Voir la [référence de `Axes.plot`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html).

### Lire les indicateurs

L'espérance de vie est un indicateur exprimé en années, pas une population
ni l'âge moyen des habitants. Le nom et l'unité de la variable doivent
rester visibles sur le graphique. Un fichier contenant des dates futures
peut inclure des projections déjà calculées ; relier ses valeurs ne produit
pas une nouvelle prévision.

Le chargeur fournit une table ; la sélection définit la série étudiée ; le
tracé en donne une représentation. Ces responsabilités sont distinctes,
même lorsqu'elles sont utilisées par le même programme.

### Questions pour vérifier sa compréhension

- Pourquoi un axe d'années ne devrait-il pas devenir une liste de catégories ?
- Quel effet une période manquante peut-elle avoir sur une ligne ?
- Pourquoi une égalité de longueurs ne suffit-elle pas à valider des coordonnées ?
- Quelle différence y a-t-il entre une mesure, une projection existante et un modèle ?
- Quels textes rendent un graphique compréhensible sans lire le code ?

## 7. Conversions, unités et comparaison — ex02

### Texte numérique et quantité

`"2500"`, `2500` et `"2.5k"` ne sont pas le même objet. La première valeur
est une chaîne convertible ; la deuxième est un nombre ; la troisième
combine une valeur et une convention d'écriture.

Certains jeux de données abrègent les quantités avec des suffixes. Il faut
inspecter le fichier réellement utilisé avant de supposer leur présence.

| Écriture conventionnelle | Quantité correspondante si cette convention est confirmée |
|---|---|
| `"4k"` ou `"4K"` | Quatre milliers : 4 000 |
| `"2.4M"` | 2,4 millions : 2 400 000 |
| `"1.1B"` | 1,1 milliard : 1 100 000 000 dans la convention anglaise |

Le `B` anglais renvoie à *billion*, soit un milliard en français. Ces suffixes
ne sont pas une syntaxe numérique reconnue directement par `float()` ou
`pd.to_numeric()`. Le choix des suffixes autorisés appartient au contrat de
conversion ; une unité inconnue ne doit pas être supprimée sans explication.

### Outils de conversion

| Outil | Rôle |
|---|---|
| `int(value)` / `float(value)` | Convertir une valeur scalaire compatible |
| `series.astype(dtype)` | Demander un type pour les valeurs d'une série |
| `pd.to_numeric(values, errors="raise")` | Convertir une collection numérique ou signaler un échec |
| `pd.to_numeric(values, errors="coerce")` | Remplacer les conversions impossibles par des valeurs manquantes |
| `series.str.strip()` | Nettoyer les espaces aux extrémités des textes |
| `series.str.endswith(suffix)` | Détecter une terminaison textuelle |
| `series.str.replace(...)` | Remplacer du texte ; préciser `regex=False` pour un remplacement littéral |
| `series.map(function)` | Appliquer une transformation à chaque valeur |

Exemple de conversion d'une petite collection sans suffixe :

```python
import pandas as pd

tokens = pd.Series(["7.5", "inconnu", "12"])
numbers = pd.to_numeric(tokens, errors="coerce")
print(numbers.isna().tolist())  # [False, True, False].
```

`coerce` n'est pas une correction : il rend l'échec repérable comme une
absence. Le programme doit ensuite choisir comment le traiter. `astype(float)`
convient à des données déjà compatibles, mais ne comprend pas davantage les
unités abrégées. Voir la [référence de `to_numeric`](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html).

Les méthodes `.str` servent à manipuler les textes d'une série ; elles ne
constituent pas un convertisseur universel de colonnes mélangeant nombres
et chaînes. Repérer les valeurs absentes avant de traiter leur texte évite
de transformer une absence en mot ordinaire. `map()` permet un traitement
personnalisé, dont la politique d'erreur doit être définie.
Voir les [outils textuels pandas](https://pandas.pydata.org/docs/user_guide/text.html).

### Représentation interne et affichage des unités

Deux décisions sont possibles : conserver une quantité en unités de base,
ou convertir toutes les valeurs dans une autre unité commune. Dans les deux
cas, l'axe doit annoncer l'unité choisie.

Un formateur de graduations peut afficher `3M` pour la valeur `3000000`
sans changer les données. À l'inverse, diviser une collection par un million
change réellement son unité. Faire les deux sans cohérence peut afficher
une grandeur erronée d'un facteur un million.

Une variation de population se lit en nombres d'habitants ; comparer deux
tailles absolues ne représente pas automatiquement un taux de croissance.
Normaliser, calculer des pourcentages ou changer d'unité répond à d'autres
questions que simplement représenter les données demandées.

### Comparer deux séries temporelles

Deux séries partageant un axe doivent utiliser une unité cohérente et des
coordonnées temporelles comparables. Le sujet demande une période précise ;
une borne supérieure incluse demande une attention particulière puisque
`range(start, stop)` et les slices positionnels excluent `stop`.

Limiter la vue avec `set_xlim()` ne supprime pas les observations en dehors
de la période. Sélectionner les données et régler la fenêtre d'affichage sont
deux opérations distinctes.

| Outil ou notion | Ce qu'il faut comprendre |
|---|---|
| `ax.plot(..., label="...")` | Associer un nom à chaque courbe |
| `ax.legend()` | Afficher les identités des séries |
| Couleurs et styles de lignes | Permettre de distinguer les séries |
| Même unité sur l'axe Y | Rendre les valeurs directement comparables |
| Sélection des dates | Respecter les bornes et maintenir les couples date-valeur |

### Questions pour vérifier sa compréhension

- Pourquoi `float("2.4M")` ne suffit-il pas à convertir cette quantité ?
- Quelle différence y a-t-il entre convertir une unité et formater une graduation ?
- Que devient une donnée invalide avec `errors="coerce"` ?
- Une légende peut-elle compenser des séries exprimées dans des unités différentes ?
- Comment vérifier qu'une borne supérieure demandée est effectivement incluse ?

## 8. Rapprocher deux tables et lire un nuage de points — ex03

### Une clé commune plutôt qu'un numéro de ligne

Deux fichiers peuvent décrire les mêmes entités dans un ordre différent,
avec des entités absentes ou supplémentaires. Les premières lignes ne
désignent donc pas nécessairement la même observation.

Une **clé** identifie l'entité à rapprocher, par exemple un code de produit.
L'**appariement** associe les observations correspondant à cette même clé.
La longueur des tables et l'ordre d'affichage ne garantissent pas cet appariement.

Expérience indépendante sur des produits :

```python
import pandas as pd

prices = pd.DataFrame({
    "sku": ["P2", "P1"],
    "price": [8.0, 5.0],
})
stocks = pd.DataFrame({
    "sku": ["P1", "P2", "P3"],
    "stock": [12, 4, 7],
})

paired = prices.merge(stocks, on="sku", how="inner", validate="one_to_one")
print(paired[["sku", "price", "stock"]])
```

Le prix de `P2` est associé à son stock `4`, même si `P2` n'occupe pas la
même ligne dans les tables initiales. `P3` n'a pas de prix ici : la jointure
interne ne le conserve pas. Cet exemple illustre l'association par clé,
pas la construction du graphique demandé dans le projet.

### Jointures, unicité et correspondance

| Outil ou paramètre | Rôle |
|---|---|
| `table.merge(other, ...)` | Rapprocher deux tables |
| `on` | Nom de la clé commune |
| `how="inner"` | Conserver les clés présentes des deux côtés |
| `how="left"` | Conserver les lignes de gauche, même sans correspondance à droite |
| `validate="one_to_one"` | Vérifier l'unicité des clés des deux côtés |
| `indicator=True` | Indiquer l'origine des correspondances dans le résultat |
| `suffixes=(..., ...)` | Distinguer les colonnes homonymes hors clé |
| `series.duplicated()` | Repérer les répétitions de clés |
| `series.is_unique` | Vérifier l'unicité des valeurs |

Des doublons peuvent multiplier les lignes lors d'une jointure. Une clé
absente ne représente pas une entité identifiée ; pandas peut faire
correspondre des clés nulles entre elles, ce qu'il faut contrôler.
Voir la [référence de `DataFrame.merge`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html).

Les opérations entre séries pandas s'alignent généralement sur les étiquettes
de leurs index, pas seulement sur les positions. L'alignement est utile
quand l'index représente une clé fiable ; un index automatique provenant de
deux fichiers ne prouve pas une identité entre leurs lignes. Des outils comme
`set_index()`, `join()` ou `align()` existent aussi : il faut en comprendre
les clés et le résultat avant de les choisir.
Voir les [rapprochements de tables pandas](https://pandas.pydata.org/docs/user_guide/merging.html).

### Conserver des couples valides

Un point exige deux mesures pour la même entité et le même contexte.
Supprimer les absences dans chaque collection séparément peut décaler les
correspondances. L'éligibilité d'une observation se décide sur le couple.

Il faut pouvoir expliquer combien d'entités ont été retenues et pourquoi
d'autres ont été exclues : absence de clé commune, mesure manquante, échec
de conversion ou incompatibilité avec l'échelle choisie. Ces contrôles
protègent le sens du graphique, pas seulement son exécution.

### Courbe et nuage de points

Une courbe exprime souvent une continuité ou un ordre. Un **nuage de points**
représente des couples de variables, sans relier artificiellement les entités.
L'abscisse est la variable portée sur X ; l'ordonnée est celle portée sur Y.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.scatter([1.2, 2.8, 4.0], [9, 13, 11], s=35, alpha=0.7)
ax.set_xlabel("Surface foliaire (cm²)")
ax.set_ylabel("Masse (g)")
ax.set_title("Trois échantillons végétaux")
plt.show()
```

| Paramètre de `scatter()` | Rôle |
|---|---|
| `x`, `y` | Coordonnées des observations correspondantes |
| `s` | Aire des marqueurs, exprimée en points typographiques au carré |
| `c` / `color` | Couleur ou valeurs servant à définir les couleurs |
| `alpha` | Transparence, utile quand des points se superposent |
| `label` | Identité de l'ensemble représenté pour la légende |

Un point peut représenter une entité sans que son nom soit affiché à côté.
Une légende décrit une série ou un groupe ; elle ne doit pas nécessairement
lister chaque observation. Voir la [référence de `Axes.scatter`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html).

### Comprendre l'indicateur économique

Le nom `income_per_person_gdppercapita_ppp_inflation_adjusted` renvoie à une
mesure par personne, ajustée selon des conventions de comparaison économique.
Une valeur par personne ne représente pas le PIB total du pays. La parité
de pouvoir d'achat (*PPP*) et l'ajustement de l'inflation visent des comparaisons
qui diffèrent d'un montant nominal converti au taux de change du jour.

La devise, l'année de référence et la définition exacte se lisent dans les
métadonnées de la source, pas dans les seules valeurs du CSV. Ne pas inventer
ces précisions dans un intitulé d'axe. Le sujet cite les données pédagogiques
de Gapminder et leur licence CC BY ; consulter les métadonnées de l'indicateur
avant de lui attribuer une unité plus précise que celle fournie.
Voir la [documentation des indicateurs Gapminder](https://www.gapminder.org/data/documentation/).

### Association et causalité

Un nuage peut montrer une tendance croissante, décroissante ou peu marquée.
Une relation courbe peut être forte sans être linéaire. Une valeur atypique,
un changement d'échelle ou des observations absentes influencent la lecture.

Un coefficient comme `Series.corr()` peut quantifier certaines associations,
mais il faut savoir quelle relation et quels couples sont mesurés. Le sujet
invite à observer une corrélation ; il ne demande pas de calculer un coefficient
ni d'ajuster une régression. Une association entre deux indicateurs ne prouve
pas qu'un indicateur cause l'autre.

### Questions pour vérifier sa compréhension

- Pourquoi deux tables de même longueur peuvent-elles être mal associées ?
- Quel risque les clés dupliquées présentent-elles lors d'une jointure ?
- Pourquoi supprimer séparément les valeurs absentes de X et de Y est-il dangereux ?
- Que représente un point, et pourquoi ne pas relier tous les points par une ligne ?
- Quelle différence y a-t-il entre montant total et indicateur par personne ?
- Pourquoi une corrélation visuelle ne démontre-t-elle pas une causalité ?

## 9. Axes, graduations et lisibilité

### Limites, positions et textes

| Notion | Question à laquelle elle répond |
|---|---|
| Limites | Quelle partie des coordonnées est visible ? |
| Échelle | Comment une valeur est-elle placée géométriquement ? |
| Graduations | Où placer les repères sur l'axe ? |
| Format des graduations | Quel texte afficher pour chaque repère ? |
| Intitulé d'axe | Quelle variable et quelle unité sont représentées ? |
| Légende | Quelle série correspond à quelle couleur ou quel symbole ? |

Ces réglages ne sont pas interchangeables. Changer les mots affichés sur un
axe ne convertit pas les données. Masquer des valeurs hors limites ne les
retire pas de la table source.

### Échelle linéaire et logarithmique

Sur une échelle linéaire, des écarts égaux donnent des distances égales.
Sur une échelle logarithmique, des rapports égaux donnent des distances égales :
`1`, `10`, `100` et `1000` sont régulièrement espacés en base 10.

`ax.set_xscale("log")` change la représentation de l'axe horizontal. Les
valeurs données au tracé restent les valeurs d'origine. Calculer d'abord
leurs logarithmes, puis activer une échelle logarithmique, appliquerait deux
transformations différentes au lieu d'une seule.

Une échelle logarithmique ordinaire nécessite des valeurs strictement
positives. Matplotlib peut masquer ou écrêter des valeurs incompatibles ;
il faut donc les contrôler explicitement plutôt que compter sur un échec.
Une grande amplitude de valeurs peut justifier ce type d'échelle ; elle
modifie la lecture des distances et des tendances.
Voir les [échelles d'axes Matplotlib](https://matplotlib.org/stable/users/explain/axes/axes_scales.html).

### Méthodes utiles

| Outil | Rôle |
|---|---|
| `ax.set_xlim(left, right)` / `ax.set_ylim(bottom, top)` | Régler les limites visibles |
| `ax.set_xscale("linear" ou "log")` | Choisir l'échelle horizontale |
| `ax.set_xticks(positions)` | Fixer les positions des graduations horizontales |
| `ax.tick_params(...)` | Régler l'apparence des graduations et de leurs textes |
| `ax.xaxis.set_major_locator(...)` | Choisir le placement automatique des repères |
| `ax.yaxis.set_major_formatter(...)` | Choisir l'écriture des valeurs sur Y |
| `fig.savefig(path, dpi=...)` | Enregistrer une figure ; outil de vérification facultatif |

Exemple de formatage d'une quantité en milliers, sans convertir la donnée :

```python
from matplotlib.ticker import FuncFormatter

formatter = FuncFormatter(lambda value, position: f"{value / 1000:g}k")
print(formatter(7500, 0))  # 7.5k.
```

Le formateur reçoit une valeur et une position de graduation ; il retourne
du texte. `MultipleLocator` permet des espacements réguliers, `MaxNLocator`
aide à limiter le nombre de repères, et `LogLocator` est adapté aux échelles
logarithmiques. Placer plusieurs centaines de textes d'années sur un axe
rend le résultat illisible.
Voir les [formateurs de graduations](https://matplotlib.org/stable/gallery/ticks/tick-formatters.html).

### Une légende utile

Le paramètre `label` associe une identité à un tracé, puis `ax.legend()`
construit la légende. Une légende distingue les séries ; elle ne remplace
pas les intitulés et unités des axes. La placer sans masquer les observations
et conserver des styles distinguables aide la comparaison.
Voir le [guide des légendes](https://matplotlib.org/stable/users/explain/axes/legend_guide.html).

Un moteur graphique, ou *backend*, relie Matplotlib à son support d'affichage.
Dans un environnement sans interface graphique, un export peut permettre
d'inspecter une figure. Il ne remplace pas l'affichage interactif demandé
si celui-ci doit être démontré pendant l'évaluation.

### Questions pour vérifier sa compréhension

- Une même distance représente-t-elle la même différence sur un axe logarithmique ?
- Pourquoi la valeur zéro est-elle incompatible avec un logarithme ordinaire ?
- Quelle différence y a-t-il entre `set_xlim()` et un filtre sur les données ?
- Pourquoi un formateur ne doit-il pas masquer une incohérence d'unité ?
- Comment choisir des graduations lisibles sans supprimer les observations ?

## 10. Erreurs, documentation et vérifications

### Validation et interception

La **validation** contrôle les préconditions : colonnes nécessaires, sélection
non vide, clés uniques, valeurs compatibles. Une **exception** signale l'échec
d'une opération. L'interception permet au programme de traiter cet échec.

| Exception ou outil | Situation à connaître |
|---|---|
| `OSError` | Famille des erreurs d'accès aux fichiers |
| `FileNotFoundError` | Chemin absent |
| `PermissionError` | Accès refusé |
| `IsADirectoryError` | Lecture d'un dossier comme un fichier |
| `UnicodeDecodeError` | Texte incompatible avec le décodage demandé |
| `pd.errors.EmptyDataError` | Aucun contenu exploitable comme colonnes par le lecteur |
| `pd.errors.ParserError` | Échec de l'analyse des champs CSV |
| `KeyError` | Étiquette ou colonne demandée absente |
| `IndexError` | Position demandée inexistante |
| `TypeError` / `ValueError` | Argument ou conversion incompatible |
| `pd.errors.MergeError` | Contraintes de jointure non satisfaites |
| `try` / `except` | Délimiter et intercepter une opération susceptible d'échouer |
| `raise` | Signaler explicitement une erreur |

Une absence de fichier, une absence de pays et une absence de mesure sont
trois situations différentes. Un message doit aider à comprendre laquelle
s'est produite. Intercepter `Exception` très largement peut masquer un défaut
de programmation ; des blocs ciblés aident à conserver un diagnostic utile.
Le sujet exige que les erreurs soient traitées sans exception non interceptée.
Voir les [exceptions Python](https://docs.python.org/3/tutorial/errors.html).

### Ce qu'une annotation ne fait pas

Une annotation exprime une intention ; elle ne vérifie pas les arguments à
l'exécution. `path: str` n'empêche pas automatiquement un appel avec `None`.
De même, un retour annoncé `DataFrame | None` oblige l'appelant à envisager
les deux issues, sans lui fournir automatiquement un contrôle.

Les valeurs manquantes et les infinis ne provoquent pas toujours d'exception.
`np.isfinite()` permet de vérifier des valeurs numériques finies, une fois
la représentation rendue compatible. « Le programme ne plante pas » et
« les données représentées sont correctes » restent deux propriétés distinctes.

### Docstrings et structure des programmes

Une **docstring** est une chaîne placée en première instruction d'une fonction.
Elle est accessible avec `help()` et `__doc__`. Un commentaire au-dessus de
la fonction ne la remplace pas. Toutes les fonctions du rendu sont concernées,
y compris les fonctions auxiliaires et `main()`.

Pour une fonction de données, expliquer son rôle, ses entrées, son résultat,
son comportement en cas d'échec et ses éventuels affichages. Pour un tracé,
préciser les variables et unités attendues. Une courte phrase suffit pour
un rôle simple ; répéter toute l'implémentation n'aide pas l'appelant.

La garde `if __name__ == "__main__":` distingue une exécution directe d'un
import. Les fichiers réutilisant le chargeur doivent pouvoir l'importer
sans déclencher sa démonstration. Un import local dépend aussi de la façon
de lancer le programme et de l'organisation des fichiers.

### Style et vérification

Depuis le dossier `python2/`, avec Flake8 installé :

```bash
python -m flake8 ex00 ex01 ex02 ex03
```

Ne citer que les dossiers qui existent pendant une réalisation progressive.
Flake8 contrôle notamment l'indentation, la longueur des lignes et les
imports inutilisés. Utiliser quatre espaces par niveau plutôt que des
tabulations. Il ne démontre ni le respect de toutes les consignes, ni la
validité des conversions, ni la qualité du graphique.

### Outils de vérification à comprendre

| Outil ou observation | Propriété contrôlée |
|---|---|
| `shape`, `columns`, `dtypes`, `head()` | Structure et contenu de la table |
| `result is None` | Contrat d'échec du chargeur |
| `empty`, `isna()`, `duplicated()` | Absences, sélections vides et clés répétées |
| `pd.testing.assert_frame_equal(a, b)` | Comparaison de tables, index, types et valeurs selon les options |
| `pd.testing.assert_series_equal(a, b)` | Comparaison de séries avec leurs métadonnées |
| `np.isfinite()` | Présence de valeurs numériques finies |
| Import du module | Absence de traitement ou fenêtre lancé à l'import |
| Observation de la figure | Variables, unités, période, échelle, titre et légende |

Une vérification doit porter sur le sens autant que sur la forme. Des données
de même taille mais mal appariées peuvent produire un graphique plausible.
Une table ne doit pas être convertie en tableau anonyme uniquement pour
faciliter une comparaison si ses étiquettes font partie de ce que l'on contrôle.

Des fichiers temporaires ou de petites tables inventées permettent d'explorer
un chemin absent, un CSV mal formé, une colonne manquante, une sélection vide,
un suffixe inconnu ou une clé dupliquée. L'apprenant choisit les cas et leurs
résultats de référence à partir du contrat, sans modifier les fichiers source
pour faire correspondre artificiellement les dimensions à un exemple.

## 11. Révision et vocabulaire

### Les distinctions à savoir expliquer

| Notions | Différence essentielle |
|---|---|
| `DataFrame` / `Series` | Table à deux axes / structure à un axe avec étiquettes |
| Index / colonne d'identifiants | Étiquettes des lignes / données tant qu'elles restent une colonne |
| Étiquette / position | Nom d'une ligne ou colonne / rang dans un axe |
| `.loc` / `.iloc` | Sélection par étiquettes / sélection par positions |
| `shape` / `size` | Longueurs des axes / nombre de cellules |
| Valeur manquante / zéro | Information absente / quantité mesurée nulle |
| Lecture / validation | Interprétation d'un fichier / contrôle de son adéquation au besoin |
| Format large / format long | Plusieurs mesures en colonnes / observations décrites en lignes |
| Conversion / formatage | Changement de représentation des données / changement du texte affiché |
| Jointure / rapprochement positionnel | Association par clé / association par rang |
| Courbe / nuage de points | Ordre ou continuité / relation entre deux variables |
| Axe linéaire / logarithmique | Distances selon les différences / distances selon les rapports |
| Intitulé / légende | Sens et unité d'un axe / identité d'une série |
| Corrélation / causalité | Association entre variables / relation de cause à effet |
| Affichage / retour | Effet visible / valeur transmise à l'appelant |

### Questions de révision transversales

1. Comment reconnaître une classe, une fonction, une méthode et un attribut ?
2. Pourquoi inspecter une table avant d'effectuer une sélection ?
3. Quelles informations `shape` compte-t-il, et quel effet un changement d'index a-t-il ?
4. Pourquoi un texte contenant des nombres n'est-il pas automatiquement numérique ?
5. Comment conserver la correspondance entre dates et mesures pendant un tri ?
6. Quelle différence y a-t-il entre limiter un axe et sélectionner une période ?
7. Pourquoi conserver les clés jusqu'à la fin du rapprochement de deux fichiers ?
8. Comment une politique sur les valeurs absentes peut-elle changer le graphique ?
9. Quels réglages de représentation changent la lecture sans modifier les données ?
10. Quelles vérifications restent nécessaires après un passage réussi de Flake8 ?

### Glossaire bref

| Terme | Sens dans le module |
|---|---|
| Dataset / jeu de données | Ensemble de données étudiées |
| CSV | Format texte de champs séparés, avec règles de citation |
| Parseur | Outil interprétant la structure d'un format |
| Schéma | Organisation attendue : colonnes, types et contraintes |
| DataFrame | Table pandas à lignes et colonnes étiquetées |
| Series | Structure pandas à un axe étiqueté |
| Index | Collection d'étiquettes d'un axe |
| `dtype` | Type de stockage des données |
| Masque | Collection booléenne utilisée pour sélectionner |
| Clé | Information utilisée pour identifier et rapprocher des entités |
| Jointure | Association de tables selon des clés |
| Appariement | Correspondance des observations d'une même entité |
| Valeur manquante | Absence d'information, distincte d'un zéro |
| Série temporelle | Mesures associées à des instants ordonnés |
| Abscisse / ordonnée | Coordonnée horizontale / coordonnée verticale |
| Nuage de points | Représentation d'observations par leurs couples de coordonnées |
| Graduation | Repère sur un axe |
| Formateur | Outil produisant le texte d'une graduation |
| Backend | Moteur reliant la figure à un support d'affichage ou d'export |
| Ordre de grandeur | Échelle multiplicative d'une quantité |
| Par habitant / per capita | Quantité rapportée au nombre de personnes |
| PPP / PPA | Parité de pouvoir d'achat |
| Contrat | Entrées, résultat, effets et échecs annoncés d'une fonction |
| API | Interface proposée par une bibliothèque ou un objet |

## 12. Documentation de référence

Le [sujet local](en.subject.pdf) définit les fichiers, signatures et exigences.
La [leçon de Python 1](../../python1/docs/lesson.md) complète les prérequis
sur NumPy, les tableaux et les objets graphiques. Pour approfondir :

- [Environnements virtuels Python](https://docs.python.org/3/library/venv.html) : isolation et activation.
- [Environnements Python dans VS Code](https://code.visualstudio.com/docs/python/environments) : sélection de l'interpréteur.
- [Premiers pas avec pandas](https://pandas.pydata.org/docs/user_guide/10min.html) : inspection et opérations courantes.
- [Structures de données pandas](https://pandas.pydata.org/docs/user_guide/dsintro.html) : `Series`, `DataFrame` et index.
- [Lecture CSV](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html) : paramètres et comportement du parseur.
- [Indexation pandas](https://pandas.pydata.org/docs/user_guide/indexing.html) : étiquettes, positions et masques.
- [Données manquantes](https://pandas.pydata.org/docs/user_guide/missing_data.html) : détection et politiques de traitement.
- [Conversion numérique](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html) : conversion stricte ou coercition.
- [Manipulation de texte](https://pandas.pydata.org/docs/user_guide/text.html) : méthodes de l'accesseur `.str`.
- [Restructuration des tables](https://pandas.pydata.org/docs/user_guide/reshaping.html) : formats large et long.
- [Jointures pandas](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html) : clés et validation.
- [Rapprochements de tables](https://pandas.pydata.org/docs/user_guide/merging.html) : fusion, jointure et alignement.
- [Copy-on-Write](https://pandas.pydata.org/docs/user_guide/migration.html#copy-on-write) : comportement des objets dérivés et affectations.
- [Démarrage Matplotlib](https://matplotlib.org/stable/users/explain/quick_start.html) : figures, zones de tracé et affichage.
- [Courbes avec `plot`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html) : coordonnées et styles.
- [Nuages de points avec `scatter`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html) : paramètres des marqueurs.
- [Échelles d'axes](https://matplotlib.org/stable/users/explain/axes/axes_scales.html) : linéaire et logarithmique.
- [Graduations et formateurs](https://matplotlib.org/stable/gallery/ticks/tick-formatters.html) : positions et textes.
- [Légendes Matplotlib](https://matplotlib.org/stable/users/explain/axes/legend_guide.html) : identification des séries.
- [Exceptions Python](https://docs.python.org/3/tutorial/errors.html) : interception et propagation.
- [Documentation Gapminder](https://www.gapminder.org/data/documentation/) : définitions et métadonnées des indicateurs.
