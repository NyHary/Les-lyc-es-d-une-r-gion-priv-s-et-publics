import matplotlib.pyplot as plt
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

# Compter les valeurs manquantes de chaque colonne
# ------
# comptages des valeurs manquantes sur tab 'resultat'.
nb_manquantes_uai_res = resultats_utiles["uai"].isna().sum()
nb_manquantes_secteur_res = resultats_utiles["secteur"].isna().sum()
nb_manquantes_txmentotal = resultats_utiles["taux_men_total"].isna().sum()
nb_manquantes_vamentotal = resultats_utiles["va_men_total"].isna().sum()

print(
    nb_manquantes_uai_res,
    nb_manquantes_secteur_res,
    nb_manquantes_txmentotal,
    nb_manquantes_vamentotal,
)

# comptages des valeurs manquantes sur tab 'ips'.
nb_manquantes_uai_ips = ips_utiles["uai"].isna().sum()
nb_manquantes_voiegt_ips = ips_utiles["ips_voie_gt"].isna().sum()

print(
    nb_manquantes_uai_ips,
    nb_manquantes_voiegt_ips,
)

print("nb lycées avant jointure :", len(resultats_utiles))
# print(resultats_utiles.shape)

# Joindre les deux fichiers par le code UAI ; compter les lycées avant et après la jointure
# ------
lycees_ips_idf = pd.merge(resultats_utiles, ips_utiles, on="uai")

print("nb lycées après jointure :", len(lycees_ips_idf))
# print(lycees_ips_idf.shape)

# -----------------------
# Calcul des indicateurs
# -----------------------
#
#  Nombre de lycées par secteur,
nb_secteur = lycees_ips_idf.groupby("secteur").size()
print("- Nbre de lycées par secteur : ", round(nb_secteur, 2))

#  Taux de mentions moyen par secteur
tx_moy_par_secteur = lycees_ips_idf.groupby("secteur")["taux_men_total"].mean()
print("- Taux de mention moyen par secteur : ", round(tx_moy_par_secteur, 2))

#  IPS moyen par secteur
ips_moy_par_secteur = lycees_ips_idf.groupby("secteur")["ips_voie_gt"].mean()
print("- IPS moyen par secteur : ", round(ips_moy_par_secteur, 2))

#  Valeur ajoutée moyenne par secteur
va_moy_par_secteur = lycees_ips_idf.groupby("secteur")["va_men_total"].mean()
print("- Valeur ajoutée moyenne par secteur : ", round(va_moy_par_secteur, 2))

# Calucul de la corrélation entre l'IPS et le taux de mentions :
correlation_ips_men = lycees_ips_idf["ips_voie_gt"].corr(
    lycees_ips_idf["taux_men_total"]
)
print(
    "- Corrélation entre l'IPS et le taux de mentions : ", round(correlation_ips_men, 2)
)
# -----------------------
# Visualisation des indicateurs
# -----------------------
#
# Nuage de points : IPS et taux de mentions, une couleur par secteur
# ------
# resultats = pd.read_csv("data/resultats-lycees-gt-rhone-2025.csv", dtype={"uai": str})
# ips = pd.read_csv("data/ips-lycees-rhone.csv", dtype={"uai": str})

# Une ligne par lycée : résultats et IPS
lycees = resultats.merge(ips[["uai", "ips_voie_gt"]], on="uai")

# Une couleur par secteur, la même dans les deux graphes
couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

# 1. Nuage de points : une couleur par secteur
for secteur in ["public", "privé sous contrat"]:
    groupe = lycees[lycees["secteur"] == secteur]
    plt.scatter(
        groupe["ips_voie_gt"],
        groupe["taux_men_total"],
        label=secteur,
        color=couleurs[secteur],
    )

plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("Taux de mentions, en %")
plt.title("IPS et taux de mentions des lycées")
plt.legend()
plt.savefig("figures/nuage-ips-mentions.png")
plt.show()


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
