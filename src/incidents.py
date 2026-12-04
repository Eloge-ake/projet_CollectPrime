# """Création, consultation, recherche, filtrage et tri des incidents."""
# from datetime import datetime

# CATEGORIES = ("Matériel", "Logiciel", "Réseau", "Autre")
# PRIORITES = ("Faible", "Normale", "Urgente")
# STATUTS = ("Nouveau", "En cours", "Résolu")
# CHAMPS = ("identifiant", "declarant", "categorie", "description", "priorite", "date_creation", "statut")
# ORDRE_PRIORITE = {"Urgente": 0, "Normale": 1, "Faible": 2}


# def valider_incident(incident):
#     if not isinstance(incident, dict):
#         raise ValueError("Un incident doit être un dictionnaire.")
#     resultat = {}
#     for champ in CHAMPS:
#         valeur = incident.get(champ)
#         if valeur is None or not str(valeur).strip():
#             raise ValueError(f"Le champ {champ} est obligatoire.")
#         resultat[champ] = str(valeur).strip()
#     resultat["identifiant"] = resultat["identifiant"].upper()
#     if resultat["categorie"] not in CATEGORIES:
#         raise ValueError(f"Catégorie invalide. Choix : {', '.join(CATEGORIES)}.")
#     if resultat["priorite"] not in PRIORITES:
#         raise ValueError(f"Priorité invalide. Choix : {', '.join(PRIORITES)}.")
#     if resultat["statut"] not in STATUTS:
#         raise ValueError(f"Statut invalide. Choix : {', '.join(STATUTS)}.")
#     try:
#         datetime.strptime(resultat["date_creation"], "%Y-%m-%d %H:%M")
#     except ValueError as exc:
#         raise ValueError("La date doit respecter le format AAAA-MM-JJ HH:MM.") from exc
#     return resultat


# def rechercher_incident(liste_incidents, identifiant):
#     code = str(identifiant).strip().upper()
#     return next((i for i in liste_incidents if i["identifiant"].upper() == code), None)


# def ajouter_incident(liste_incidents, incident, historique=None):
#     nouveau = valider_incident(incident)
#     if rechercher_incident(liste_incidents, nouveau["identifiant"]):
#         raise ValueError(f"L'identifiant {nouveau['identifiant']} existe déjà.")
#     liste_incidents.append(nouveau)
#     if historique is not None:
#         from .historique import enregistrer_operation
#         enregistrer_operation(historique, nouveau["identifiant"], "Incident créé")
#     return nouveau


# def creer_incident(identifiant, declarant, categorie, description, priorite,
#                    date_creation=None, statut="Nouveau", liste_incidents=None, historique=None):
#     donnees = {
#         "identifiant": identifiant, "declarant": declarant, "categorie": categorie,
#         "description": description, "priorite": priorite,
#         "date_creation": date_creation or datetime.now().strftime("%Y-%m-%d %H:%M"),
#         "statut": statut,
#     }
#     return ajouter_incident(liste_incidents, donnees, historique) if liste_incidents is not None else valider_incident(donnees)


# def consulter_incident(liste_incidents, identifiant):
#     return rechercher_incident(liste_incidents, identifiant)


# def rechercher_incidents(liste_incidents, terme):
#     terme = str(terme).strip().casefold()
#     champs = ("identifiant", "declarant", "categorie", "description")
#     return [i for i in liste_incidents if any(terme in str(i[c]).casefold() for c in champs)]


# def filtrer_par_statut(liste_incidents, statut):
#     if statut not in STATUTS:
#         raise ValueError(f"Statut invalide. Choix : {', '.join(STATUTS)}.")
#     return [i for i in liste_incidents if i["statut"] == statut]


# def trier_par_priorite(liste_incidents):
#     return sorted(liste_incidents, key=lambda i: ORDRE_PRIORITE[i["priorite"]])


# def modifier_statut(liste_incidents, identifiant, nouveau_statut, historique=None):
#     if nouveau_statut not in STATUTS:
#         raise ValueError(f"Statut invalide. Choix : {', '.join(STATUTS)}.")
#     incident = consulter_incident(liste_incidents, identifiant)
#     if incident is None:
#         raise ValueError(f"Incident {identifiant} introuvable.")
#     ancien = incident["statut"]
#     if ancien == "Résolu" and nouveau_statut != "Résolu":
#         raise ValueError("Un incident résolu ne peut pas être réactivé.")
#     if ancien != nouveau_statut:
#         incident["statut"] = nouveau_statut
#         if historique is not None:
#             from .historique import enregistrer_operation
#             enregistrer_operation(historique, incident["identifiant"], f"Statut modifié : {ancien} -> {nouveau_statut}")
#     return incident














































"""Création, consultation, recherche, filtrage et tri des incidents."""
from datetime import datetime

CATEGORIES = ("Matériel", "Logiciel", "Réseau", "Autre")
PRIORITES = ("Faible", "Normale", "Urgente")
STATUTS = ("Nouveau", "En cours", "Résolu")

CHAMPS = (
    "identifiant",
    "declarant",
    "categorie",
    "description",
    "priorite",
    "date_creation",
    "statut"
)

ORDRE_PRIORITE = {
    "Urgente": 0,
    "Normale": 1,
    "Faible": 2
}


# ==================================================
# VALIDATION DES INCIDENTS
# ==================================================

def valider_incident(incident):
    if not isinstance(incident, dict):
        raise ValueError("Un incident doit être un dictionnaire.")

    resultat = {}

    for champ in CHAMPS:
        valeur = incident.get(champ)

        if valeur is None or not str(valeur).strip():
            raise ValueError(f"Le champ {champ} est obligatoire.")

        resultat[champ] = str(valeur).strip()

    resultat["identifiant"] = resultat["identifiant"].upper()

    if resultat["categorie"] not in CATEGORIES:
        raise ValueError(
            f"Catégorie invalide. Choix : {', '.join(CATEGORIES)}."
        )

    if resultat["priorite"] not in PRIORITES:
        raise ValueError(
            f"Priorité invalide. Choix : {', '.join(PRIORITES)}."
        )

    if resultat["statut"] not in STATUTS:
        raise ValueError(
            f"Statut invalide. Choix : {', '.join(STATUTS)}."
        )

    try:
        datetime.strptime(
            resultat["date_creation"],
            "%Y-%m-%d %H:%M"
        )
    except ValueError as exc:
        raise ValueError(
            "La date doit respecter le format AAAA-MM-JJ HH:MM."
        ) from exc

    return resultat


# ==================================================
# INDEXATION DES INCIDENTS
# ==================================================

def construire_index_incidents(liste_incidents):
    """Construit un dictionnaire pour accéder rapidement aux incidents."""

    return {
        incident["identifiant"].strip().upper(): incident
        for incident in liste_incidents
    }


# ==================================================
# RECHERCHE D'UN INCIDENT
# ==================================================

def rechercher_incident(liste_incidents, identifiant, index=None):
    """Recherche un incident par son identifiant."""

    code = str(identifiant).strip().upper()

    # Recherche directe dans le dictionnaire : O(1) en moyenne
    if index is not None:
        return index.get(code)

    # Ancienne méthode conservée pour la compatibilité
    return next(
        (
            incident
            for incident in liste_incidents
            if incident["identifiant"].upper() == code
        ),
        None
    )


# ==================================================
# AJOUT D'UN INCIDENT
# ==================================================

def ajouter_incident(liste_incidents, incident, historique=None, index=None):
    """Valide et ajoute un incident."""

    nouveau = valider_incident(incident)

    if rechercher_incident(
        liste_incidents,
        nouveau["identifiant"],
        index
    ):
        raise ValueError(
            f"L'identifiant {nouveau['identifiant']} existe déjà."
        )

    liste_incidents.append(nouveau)

    # Mise à jour de l'index après l'ajout
    if index is not None:
        index[nouveau["identifiant"]] = nouveau

    if historique is not None:
        from .historique import enregistrer_operation

        enregistrer_operation(
            historique,
            nouveau["identifiant"],
            "Incident créé"
        )

    return nouveau


# ==================================================
# CRÉATION D'UN INCIDENT
# ==================================================

def creer_incident(
    identifiant,
    declarant,
    categorie,
    description,
    priorite,
    date_creation=None,
    statut="Nouveau",
    liste_incidents=None,
    historique=None,
    index=None
):
    donnees = {
        "identifiant": identifiant,
        "declarant": declarant,
        "categorie": categorie,
        "description": description,
        "priorite": priorite,
        "date_creation": date_creation or datetime.now().strftime(
            "%Y-%m-%d %H:%M"
        ),
        "statut": statut
    }

    if liste_incidents is not None:
        return ajouter_incident(
            liste_incidents,
            donnees,
            historique,
            index
        )

    return valider_incident(donnees)


# ==================================================
# CONSULTATION D'UN INCIDENT
# ==================================================

def consulter_incident(liste_incidents, identifiant, index=None):
    return rechercher_incident(
        liste_incidents,
        identifiant,
        index
    )


# ==================================================
# RECHERCHE PAR TERME
# ==================================================

def rechercher_incidents(liste_incidents, terme):
    terme = str(terme).strip().casefold()

    champs = (
        "identifiant",
        "declarant",
        "categorie",
        "description"
    )

    return [
        incident
        for incident in liste_incidents
        if any(
            terme in str(incident[champ]).casefold()
            for champ in champs
        )
    ]


# ==================================================
# FILTRAGE PAR STATUT
# ==================================================

def filtrer_par_statut(liste_incidents, statut):
    if statut not in STATUTS:
        raise ValueError(
            f"Statut invalide. Choix : {', '.join(STATUTS)}."
        )

    return [
        incident
        for incident in liste_incidents
        if incident["statut"] == statut
    ]


# ==================================================
# TRI PAR PRIORITÉ
# ==================================================

def trier_par_priorite(liste_incidents):
    return sorted(
        liste_incidents,
        key=lambda incident: ORDRE_PRIORITE[incident["priorite"]]
    )


# ==================================================
# MODIFICATION DU STATUT
# ==================================================

def modifier_statut(
    liste_incidents,
    identifiant,
    nouveau_statut,
    historique=None,
    index=None
):
    if nouveau_statut not in STATUTS:
        raise ValueError(
            f"Statut invalide. Choix : {', '.join(STATUTS)}."
        )

    incident = consulter_incident(
        liste_incidents,
        identifiant,
        index
    )

    if incident is None:
        raise ValueError(f"Incident {identifiant} introuvable.")

    ancien = incident["statut"]

    if ancien == "Résolu" and nouveau_statut != "Résolu":
        raise ValueError(
            "Un incident résolu ne peut pas être réactivé."
        )

    if ancien != nouveau_statut:
        incident["statut"] = nouveau_statut

        if historique is not None:
            from .historique import enregistrer_operation

            enregistrer_operation(
                historique,
                incident["identifiant"],
                f"Statut modifié : {ancien} -> {nouveau_statut}"
            )

    return incident
