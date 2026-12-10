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
# Visu Nuage de points : IPS et taux de mentions, une couleur par secteur
# ------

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
# plt.show()

# ----------------------
# Visu Par tranche d'IPS : taux de mentions moyen de chaque secteur, avec l'effectif de chaque barre
# ------

# 2. Taux de mentions moyen par tranche d'IPS et par secteur
bornes = [0, 110, 125, 140, 200]
noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
lycees["tranche"] = pd.cut(lycees["ips_voie_gt"], bins=bornes, labels=noms)

moyennes = lycees.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()
tableau = moyennes.unstack()
print(tableau.round(1))
print(lycees.groupby(["tranche", "secteur"], observed=False).size().unstack())

tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])
plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.savefig("figures/tranches-ips.png")
# plt.show()
# ------
