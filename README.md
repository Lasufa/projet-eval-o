# Projet EvalO

## Groupe de projet
- **Sileye FRANCHET**
- **Ilan GODZIK**
- **Alexandre GUIHARD**
- **Bastien MONET**

## Prérequis

### MariaDB
L'application utilise une base de données MariaDB. Il est donc nécessaire d'avoir un serveur MariaDB installé

### Python
L'application étant développée avec le framework Python Flask, il est indispensable d'avoir une version de Python installé sur votre
machine

## Installation

### Packages
Pour utiliser l'application, il faut, dans un premier temps, installer tous les packages nécessaires au bon fonctionnement de
l'application. Pour cela, vous devez exécuter les commandes suivantes:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Base de données
Ensuite, il est indispensable d'exécuter les fichiers SQL afin de créer les tables utilisées par l'application. Il faut donc:

**1. Vous connecter à votre base de données:**
```bash
cd bd
mysql -h \<serveur_bd\> -u \<identifiant\> -p
```
**2. Exécuter le fichier execute.sql ou exécuter l'ensemble des fichiers:**
```mariadb
use <base_de_donnees>;
source execute.sql
```
ou
```mariadb
source tables.sql
source functions.sql
source triggers.sql
```

**3. Insérer des données dans cette base de données :**
```mariadb
source inserts.sql
```
ou
```bash
cd ..
flask loaddb EvalO/data/inserts.yaml
```

## Utilisation
Pour lancer le serveur Flask, vous devez exécuter la commande suivante dans un terminal:
```bash
flask run
```

Une fois le serveur lancé, aller sur l'adresse suivante sur votre navigateur: 

**http://127.0.0.1:5000** ou **http://localhost:5000**

## Tests
Pour lancer les tests et obtenir le taux de couverture de tests sur une page html, il faut lancer les commandes suivantes:
```bash
coverage run -m pytest
coverage html
```