
import timeit
from src.incidents import (
    rechercher_incident,
    filtrer_par_statut,
    trier_par_priorite
)
from src.statistiques import calculer_statistiques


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


def mesurer_performance(fonction, nombre=10):
    temps = timeit.timeit(fonction, number=nombre)
    return (temps / nombre) * 1000


def lancer_profilage():

    tailles = [100, 1000, 10000, 100000]

    print("\n========== TEST DE PROFILAGE ==========")

    for taille in tailles:

        incidents = generer_incidents(taille)

        # Recherche du dernier incident
        recherche = lambda: rechercher_incident(
            incidents, f"INC{taille - 1:06}"
        )

        # Filtrage
        filtrage = lambda: filtrer_par_statut(
            incidents, "Nouveau"
        )

        # Tri
        tri = lambda: trier_par_priorite(incidents)

        # Statistiques
        statistiques = lambda: calculer_statistiques(incidents)

        print(f"\nNombre d'incidents : {taille}")

        print("Recherche :",
              round(mesurer_performance(recherche), 4), "ms")

        print("Filtrage :",
              round(mesurer_performance(filtrage), 4), "ms")

        print("Tri :",
              round(mesurer_performance(tri), 4), "ms")

        print("Statistiques :",
              round(mesurer_performance(statistiques), 4), "ms")

    print("\n========== FIN DU PROFILAGE ==========")


if __name__ == "__main__":
    lancer_profilage()
