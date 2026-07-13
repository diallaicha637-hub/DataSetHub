# DataSetHub

## Description

DataSetHub est une application web développée avec Flask permettant à un utilisateur de :

- créer un compte ;
- se connecter ;
- ajouter un jeu de données CSV ;
- consulter ses jeux de données ;
- stocker les fichiers CSV dans un dossier personnel.

---

## Technologies utilisées

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- SQLite
- HTML / CSS

---

## Installation

### 1. Cloner ou télécharger le projet

```bash
git clone <url-du-projet>
```

ou copier le dossier DataSetHub.

### 2. Créer un environnement virtuel

```bash
python -m venv venv
```

### 3. Activer l'environnement virtuel

Sous Windows

```bash
venv\Scripts\activate
```

Sous Linux/Mac

```bash
source venv/bin/activate
```

### 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## Lancement de l'application

Exécuter :

```bash
python run.py
```

L'application sera accessible à l'adresse :

```
http://127.0.0.1:5000
```

---

## Fonctionnalités

- Inscription
- Connexion
- Déconnexion
- Authentification avec Flask-Login
- Ajout de datasets CSV
- Validation des fichiers CSV
- Stockage des fichiers dans le dossier de chaque utilisateur
- Tableau de bord affichant les datasets de l'utilisateur

---

## Structure du projet

```
DataSetHub
│
├── app
│   ├── static
│   ├── templates
│   ├── auth.py
│   ├── forms.py
│   ├── models.py
│   ├── routes.py
│   └── __init__.py
│
├── config.py
├── run.py
├── requirements.txt
└── README.md
```

---

## Auteur

Projet réalisé dans le cadre du module Flask - Licence 2 Data Science et Big Data.