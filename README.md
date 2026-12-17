# Sociologists

Projet exploratoire d'humanités numériques : étudier une population de sociologues à partir des Linked Open Data, pour apprendre les technologies du web sémantique (RDF, SPARQL, triplestore) et des méthodes d'analyse de données avec Python.

## Question de recherche

**Comment la population des sociologues a-t-elle évolué dans le temps, dans l'espace et dans les institutions ?**

## Population

La population étudiée est celle des **sociologues recensés dans Wikidata**. Elle est définie par la profession (`P106`) « sociologue » (`Q2306091`) :

```sparql
?person wdt:P106 wd:Q2306091 .
```

`P106` sert uniquement à délimiter la population : les autres professions de ces personnes ne sont pas récupérées.

## Sources

| Source | Rôle |
|---|---|
| [Wikidata](https://query.wikidata.org/) | Source principale |
| [DBpedia](https://dbpedia.org/sparql) | Complément éventuel |


## Démarche

| # | Étape | Données | Analyses |
|---|---|---|---|
| 1 | Population | Sociologues et leurs noms | Effectif de référence, couverture des noms |
| 2 | Temps | Dates de naissance et leur précision | Distribution par année et par décennie |
| 3 | Générations | — | Découpage en générations sociologiquement pertinent |
| 4 | Espace | Lieux de naissance, pays, coordonnées | Répartition géographique, par génération |
| 5 | Bivariées | Genre, éventuellement nationalité | Croisements de variables qualitatives |
| 6 | Institutions | Employeurs (avec dates), formations | Réseau sociologues–institutions |
| 7 | Clustering | — | Groupes sur variables qualitatives |


## Installation

### Environnement Python

Python 3.14 (conda-forge).

```bash
conda create -n sociologists -c conda-forge python=3.14
conda activate sociologists
conda env update -f environment.yml
python -m pip install -e .
```

La dernière commande installe le package `sociologists` en mode développement, pour pouvoir l'importer depuis les notebooks.

### Triplestore

```bash
docker compose up -d
```

Lance GraphDB sur [http://localhost:7200](http://localhost:7200) et crée le repository `sociologists`. Le conteneur `graphdb-init` s'arrête une fois le repository créé : c'est normal.

L'endpoint utilisé par Python se configure avec la variable d'environnement `GRAPHDB_ENDPOINT` (par défaut `http://localhost:7200/repositories/sociologists`).

## Technologies

RDF, SPARQL, Wikidata, DBpedia, GraphDB, Docker, Python, Jupyter, SPARQLWrapper, Pandas.

## Ressources

- [Cours LOD and data analysis](https://historian.digital/courses/lod-and-data-analysis/)
- [Introduction au web sémantique et aux LOD](https://historian.digital/tutorials/RDF_SPARQL/introduction-semantic-web-lod.html)
- [Projet astronomers](https://github.com/Sciences-historiques-numeriques/astronomers/blob/main/documentation/wikidata/Wikidata-exploration.md), modèle de démarche
- [YASGUI](https://yasgui.matdata.eu/), éditeur SPARQL
- [LOD4HSS](https://lod4hss.org/) et [principes FAIR](https://lod4hss.org/guides/more-about-fair)
- [Élites suisses](https://elites-suisses.lod4hss.org/), exemple de projet
