from collections import deque

# File d'attente des incidents
file_attente = deque()

# Liste des incidents en cours de traitement
incidents_en_cours = []

# Liste de tous les incidents connus
tous_les_incidents = []


# Initialiser le module avec les incidents existants
def initialiser_traitement(incidents):
    file_attente.clear()
    incidents_en_cours.clear()
    tous_les_incidents.clear()

    for incident in incidents:
        tous_les_incidents.append(incident)

        if incident["statut"] == "Nouveau":
            file_attente.append(incident)

        elif incident["statut"] == "En cours":
            incidents_en_cours.append(incident)


# Ajouter un incident dans la file d'attente
def ajouter_incident(incident):

    if incident["statut"] != "Nouveau":
        raise ValueError("Seuls les nouveaux incidents peuvent être ajoutés.")

    if any(
        i["identifiant"] == incident["identifiant"]
        for i in tous_les_incidents
    ):
        raise ValueError("Cet incident existe déjà.")

    tous_les_incidents.append(incident)
    file_attente.append(incident)

    return incident


# Afficher la file d'attente
def afficher_file():
    return list(file_attente)


# Prendre en charge le prochain incident
def prendre_en_charge():

    if not file_attente:
        return None

    incident = file_attente.popleft()

    incident["statut"] = "En cours"

    incidents_en_cours.append(incident)

    return incident


# Modifier le statut d'un incident
def modifier_statut(identifiant, nouveau_statut):

    statuts_autorises = (
        "Nouveau",
        "En cours",
        "Résolu"
    )

    if nouveau_statut not in statuts_autorises:
        raise ValueError("Statut non autorisé.")

    for incident in tous_les_incidents:

        if incident["identifiant"] == identifiant:

            ancien_statut = incident["statut"]

            if ancien_statut == "Résolu":
                raise ValueError(
                    "Un incident résolu ne peut plus être modifié."
                )

            if ancien_statut == "Nouveau":
                file_attente.remove(incident)

            if ancien_statut == "En cours":
                incidents_en_cours.remove(incident)

            incident["statut"] = nouveau_statut

            if nouveau_statut == "Nouveau":
                file_attente.append(incident)

            elif nouveau_statut == "En cours":
                incidents_en_cours.append(incident)

            return incident

    raise ValueError("Incident introuvable.")


# Résoudre un incident
def resoudre_incident(identifiant):

    for incident in incidents_en_cours:

        if incident["identifiant"] == identifiant:

            incident["statut"] = "Résolu"

            incidents_en_cours.remove(incident)

            return incident

    raise ValueError(
        "Incident introuvable ou non pris en charge."
    )


# Afficher les incidents en cours
def afficher_incidents_en_cours():
    return list(incidents_en_cours)