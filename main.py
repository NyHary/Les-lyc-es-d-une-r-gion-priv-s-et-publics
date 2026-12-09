import pandas as pd

# Lire les deux fichiers avec pd.read_csv, code uai en texte

colonnes_en_texte = {"uai": str}

resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    dtype=colonnes_en_texte,
    sep=";",
)
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", dtype=colonnes_en_texte, sep=";")

# -----------------------
# Extraction et Nettoyage
# -----------------------
#
# Garder la région choisie et l'année : session 2025, rentrée 2024-2025
# ------
# Sélection des résultats 2025 sur la région IDF code 11.
mask_res_idf_2025 = (resultats["code_region"] == 11) & (resultats["annee"] == 2025)
resultats = resultats[mask_res_idf_2025]
#
# Sélection des ips sur la région idf (code = 11) et rentree scolaire '2024-2025'.
mask_ips_idf_2425 = (ips["code_region_insee"] == 11) & (
    ips["rentree_scolaire"] == "2024-2025"
)
ips = ips[mask_ips_idf_2425]

# Garder les colonnes utiles : uai, secteur, taux_men_total, va_men_total, ips_voie_gt
# ------
resultats_utiles = resultats[["uai", "secteur", "taux_men_total", "va_men_total"]]
ips_utiles = ips[["uai", "ips_voie_gt"]]

# print(resultats_utiles)
print(resultats_utiles.shape)
# print(ips_utiles)
print(ips_utiles.shape)

# Compter les valeurs manquantes de chaque colonne
# ------
# comptages des valeurs manquantes sur tab 'resultat'.
nb_manquantes_uai_res = resultats_utiles["uai"].isna().sum()
nb_manquantes_secteur_res = resultats_utiles["secteur"].isna().sum()
# nb_manquantes_cdregion_res = resultats_utiles["code_region"].isna().sum()
nb_manquantes_txmentotal = resultats_utiles["taux_men_total"].isna().sum()
nb_manquantes_vamentotal = resultats_utiles["va_men_total"].isna().sum()

print(
    nb_manquantes_uai_res,
    nb_manquantes_secteur_res,
    # nb_manquantes_cdregion_res,
    nb_manquantes_txmentotal,
    nb_manquantes_vamentotal,
)

# comptages des valeurs manquantes sur tab 'ips'.
nb_manquantes_uai_ips = ips_utiles["uai"].isna().sum()
# nb_manquantes_secteur_ips = ips_utiles["secteur"].isna().sum()
# nb_manquantes_cdregion_ips = ips_utiles["code_region"].isna().sum()
nb_manquantes_voiegt_ips = ips_utiles["ips_voie_gt"].isna().sum()

print(
    nb_manquantes_uai_ips,
    # nb_manquantes_secteur_ips,
    # nb_manquantes_cdregion_ips,
    nb_manquantes_voiegt_ips,
)

print("nb lycées avant jointure :", len(resultats_utiles))

# Joindre les deux fichiers par le code UAI ; compter les lycées avant et après la jointure
# ------
resultats_ips_idf = pd.merge(resultats_utiles, ips_utiles, on="uai")

print("nb lycées après jointure :", len(resultats_ips_idf))

print(resultats_ips_idf)

# -----------------------
# Calcul et Visualisation
# -----------------------
# Par secteur :
#
#   nombre de lycées,
nb_secteur = resultats_ips_idf.groupby("secteur").size()
print("Nbre de lycées :", nb_secteur)
#   Taux de mentions moyen,
tx_men_moyen = "taux_men_total".mean()
print("Taux de mention moyen :", tx_men_moyen)

#   IPS moyen,
#   valeur ajoutée moyenne
#
#
#
# ----------------------

# Chaque niveau : le fichier a lire et la colonne de l'IPS
# niveaux = {
#     "colleges": {"fichier": "data/ips-colleges-rhone.csv", "colonne": "ips"},
#     "lycees": {"fichier": "data/ips-lycees-rhone.csv", "colonne": "ips_etab"},
# }

# lignes = []
# for niveau, infos in niveaux.items():
#     table = pd.read_csv(infos["fichier"])
#     ips = table[infos["colonne"]]
#     ligne = {
#         "niveau": niveau,
#         "etablissements": len(table),
#         "ips_moyen": round(ips.mean(), 1),
#         "ips_median": round(ips.median(), 1),  # nouvelle ligne
#         "ips_min": ips.min(),
#         "ips_max": ips.max(),
#     }
#     lignes.append(ligne)

# synthese = pd.DataFrame(lignes)
# synthese.to_csv("synthese.csv", index=False)
# print("Niveaux :", len(synthese))
# print(synthese)
