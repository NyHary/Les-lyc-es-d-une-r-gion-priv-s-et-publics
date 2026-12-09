## Projet IPS :
    un script qui lit les fichiers de l'IPS (indice de positionnement social) des collèges et des lycées dans une boucle et écrit un CSV de synthèse.

## Les donnees	les deux fichiers, ce que represente une ligne, la source (DEPP, data.education.gouv.fr), la licence (Licence Ouverte 2.0) :
    ips-colleges-rhones.csv   : IPS des 173 collèges du Rhône, rentrée 2024-2025
    ips-lycees-rhones.csv     : IPS des 115 lycées du Rhône, rentrée 2024-2025

## Installer pandas puis lancer le script :
    uv venv
    uv pip install -r requirements.txt
    uv run python main.py

## Lancer :
    uv run python main.py

## Résultats :
    Niveaux : 2
     niveau  etablissements  ips_moyen  ips_median  ips_min  ips_max
            0  colleges             173      110.8       110.5     69.1    154.1
            1    lycees             115      112.1       114.7     69.6    153.3
