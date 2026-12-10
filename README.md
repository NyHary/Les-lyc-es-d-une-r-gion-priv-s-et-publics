## Projet Brief 6 bis Les lycées d'une région : privés et publics :
    La demande : dans une région données; les lycées privés font-ils mieux que les lycées publics ?
    Refaire le chemin de l'exemple des lycées du Rhône sur une région choisie, du besoin à la phrase de restitution, et le rendre dans un dépôt GitHub.

## Région choisie :
   Ile De France
    
## Les données :
    Jeu 1 :
    fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv: un lycée, une session : secteur, taux de mentions, valeur ajoutée

    Jeu 2 :
    fr-en-ips-lycees-ap2023.csv : un lycée, une rentrée : IPS de la voie générale et technologique

    Source des deux jeux : DEPP, data.education.gouv.fr, Licence Ouverte 2.0

## Outils , Installation 
    - Python
    - Pandas
    - Matplotlib
    - Tabulate
    - venv : (projet_lycees_region) PS C:\projets\projet_lycees_region>
       
## Le lancement :
    uv run python main.py

## Résultats par secteur :
+--------------------+--------------------+------------------------------+-------------+--------------------------+
| secteur            |   Nombre de lycées |   Taux de mentions moyen (%) |   IPS moyen |   Valeur ajoutée moyenne |
+====================+====================+==============================+=============+==========================+
| privé sous contrat |                162 |                        80.34 |       142.3 |                     1.82 |
+--------------------+--------------------+------------------------------+-------------+--------------------------+
| public             |                310 |                        51.8  |       113.8 |                    -2.67 |
+--------------------+--------------------+------------------------------+-------------+--------------------------+

Corrélation entre l'IPS et le taux de mentions :  0.85

## Les 2 graphiques :
    - Nuage de points   : IPS et taux de mentions
        ![figures](figures/nuage-ips-mentions.png)
    
    - Par tranche d'IPS : taux de mentions moyen de chaque secteur
        ![figures](figures/tranches-ips.png)


## Restitution :

