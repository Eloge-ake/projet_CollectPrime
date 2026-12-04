
def nombre_total_incidents(incidents):
    total = len(incidents)
    return total



def nombre_incidents_par_statut(incidents, statut):
    compteur = 0

    for incident in incidents:
        if incident["statut"] == statut:
            compteur += 1

    return compteur



def nombre_incidents_urgents(incidents):
    compteur = 0

    for incident in incidents:
        if incident["priorite"] == "Urgente":
            compteur += 1

    return compteur



if __name__ == "__main__":
    from src.donnees_initiales import incidents

    print("Total :", nombre_total_incidents(incidents))
    print("Nouveaux :", nombre_incidents_par_statut(incidents, "Nouveau"))
    print("En cours :", nombre_incidents_par_statut(incidents, "En cours"))
    print("Résolus :", nombre_incidents_par_statut(incidents, "Résolu"))
    print("Urgents :", nombre_incidents_urgents(incidents))