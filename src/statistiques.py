"""Calcul et affichage des indicateurs du tableau de bord."""


def calculer_statistiques(liste_incidents):
    return {
        "total": len(liste_incidents),
        "nouveaux": sum(i["statut"] == "Nouveau" for i in liste_incidents),
        "en_cours": sum(i["statut"] == "En cours" for i in liste_incidents),
        "resolus": sum(i["statut"] == "Résolu" for i in liste_incidents),
        "urgents": sum(i["priorite"] == "Urgente" for i in liste_incidents),
    }


def afficher_statistiques(liste_incidents):
    stats = calculer_statistiques(liste_incidents)
    print("\n========== TABLEAU DE BORD ==========")
    print(f"Nombre total d'incidents : {stats['total']}")
    print(f"Incidents nouveaux       : {stats['nouveaux']}")
    print(f"Incidents en cours       : {stats['en_cours']}")
    print(f"Incidents résolus        : {stats['resolus']}")
    print(f"Incidents urgents        : {stats['urgents']}")
    print("=====================================\n")
    return stats
