
"""Test de profilage des performances de HELP DESK."""

import timeit

from src.incidents import (
    rechercher_incident,
    construire_index_incidents,
    filtrer_par_statut,
    trier_par_priorite
)

from src.statistiques import calculer_statistiques


# ==================================================
# GENERATION DES DONNEES
# ==================================================

def generer_incidents(nombre):
    incidents = []

    for i in range(nombre):
        incidents.append({
            "identifiant": f"INC{i:06}",
            "declarant": f"Utilisateur {i}",
            "categorie": "Logiciel",
            "description": "Problème informatique",
            "priorite": ["Faible", "Normale", "Urgente"][i % 3],
            "date_creation": "2026-12-04 10:00",
            "statut": ["Nouveau", "En cours", "Résolu"][i % 3]
        })

    return incidents


# ==================================================
# MESURE DES PERFORMANCES
# ==================================================

def mesurer_performance(fonction, nombre=10):
    temps = timeit.timeit(fonction, number=nombre)
    return (temps / nombre) * 1000


# ==================================================
# PROFILAGE
# ==================================================

def lancer_profilage():

    tailles = [100, 1000, 10000, 100000]

    print("\n========== TEST DE PROFILAGE ==========")

    for taille in tailles:

        incidents = generer_incidents(taille)

        # Création de l'index
        index = construire_index_incidents(incidents)

        identifiant = f"INC{taille - 1:06}"

        # Recherche avec l'ancienne méthode
        recherche_lineaire = lambda: rechercher_incident(
            incidents,
            identifiant
        )

        # Recherche avec le dictionnaire
        recherche_dictionnaire = lambda: rechercher_incident(
            incidents,
            identifiant,
            index
        )

        # Temps nécessaire pour construire le dictionnaire
        indexation = lambda: construire_index_incidents(incidents)

        # Filtrage
        filtrage = lambda: filtrer_par_statut(
            incidents,
            "Nouveau"
        )

        # Tri
        tri = lambda: trier_par_priorite(incidents)

        # Statistiques
        statistiques = lambda: calculer_statistiques(incidents)

        print(f"\nNombre d'incidents : {taille}")
        print("-" * 45)

        # Recherche linéaire
        temps_lineaire = mesurer_performance(
            recherche_lineaire
        )

        print(
            "Recherche linéaire :",
            round(temps_lineaire, 4),
            "ms"
        )

        # Recherche par dictionnaire
        temps_dictionnaire = mesurer_performance(
            recherche_dictionnaire
        )

        print(
            "Recherche dictionnaire :",
            round(temps_dictionnaire, 4),
            "ms"
        )

        # Gain de performance
        if temps_dictionnaire > 0:
            gain = temps_lineaire / temps_dictionnaire

            print(
                "Accélération :",
                round(gain, 2),
                "fois"
            )

        # Temps de construction de l'index
        temps_indexation = mesurer_performance(
            indexation,
            nombre=5
        )

        print(
            "Construction de l'index :",
            round(temps_indexation, 4),
            "ms"
        )

        # Filtrage
        print(
            "Filtrage :",
            round(mesurer_performance(filtrage), 4),
            "ms"
        )

        # Tri
        print(
            "Tri :",
            round(mesurer_performance(tri), 4),
            "ms"
        )

        # Statistiques
        print(
            "Statistiques :",
            round(mesurer_performance(statistiques), 4),
            "ms"
        )

    print("\n========== FIN DU PROFILAGE ==========")


if __name__ == "__main__":
    lancer_profilage()
