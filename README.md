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
Ce que l'ensemble des résultats nous apprennent sur la région IDF:

    Sur les 472 lycée d'Ile-de-France étudiés pour la session du Bac 2025 :

    1/  Le profil social (IPS) joue un rôle important dans les résultats :
        Les lycées accueillant des élèves socialement plus favorisés présentent généralement de meilleurs 
        taux de mentions moyen (80,34 % pour le privé contre 51,80 % pour le public).
        De plus, la corrélation de 0.85 entre l'IPS et le taux de mentions le confirme.
        
    
    2/  Les lycées privés conservent un avantage dans les quatres tranches d'IPS :
        Pour une tranche d'IPS similaire, le taux de mentions moyen du privé reste supérieur à celui du public.
        Cet avantage se réduit dans les tranches d'IPS plus élévées pour lesquelles les effectifs
        de lycées privés et publics sont  plus importants. 
    
    3/  La valeur ajoutée est moyenne est favorable au privé :
            +1,82 point dans le privé contre -2,67 points dans le public.

    Conclusion générale :
        Dans cet échantillon, les lycées privés sous contrat présentent des résultats moyens supérieurs à 
        ceux des lycées publics, y compris à IPS comparable.
#
