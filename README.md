# 5CLOU - Projet
Loïse Talluau & Mathieu Perrot

## Set up
Création d'un environnement virtuel, installation des librairies et déploiement du docker.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Tests
### Test récupération des données de l'API avionStack
```bash
python .\tests\tests_get_avionstack_data.py
```

- **Résultat attendu** : Affichage de 5 avions en vol en temps réel.
