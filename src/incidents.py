
<<<<<<< Updated upstream
from datetime import datetime

CATEGORIES_AUTORISEES = (
    "Matériel",
    "Logiciel",
    "Réseau",
    "Autre"
)

PRIORITES_AUTORISEES = (
    "Faible",
    "Normale",
    "Urgente"
)

STATUTS_AUTORISES = (
    "Nouveau",
    "En cours",
    "Résolu"
)

ORDRE_PRIORITES = {
    "Urgente": 0,
    "Normale": 1,
    "Faible": 2
}


def _verifier_champ(valeur, nom):
    if not isinstance(valeur, str) or not valeur.strip():
        raise ValueError(f"Le champ {nom} est obligatoire.")

    return valeur.strip()


def _generer_identifiant(incidents):
    numeros = []

    for incident in incidents:
        identifiant = incident.get("identifiant", "")

        if isinstance(identifiant, str) and identifiant.startswith("INC"):
            suffixe = identifiant[3:]

            if suffixe.isdigit():
                numeros.append(int(suffixe))

    prochain = max(numeros, default=0) + 1

    identifiants_existants = {
        incident.get("identifiant") for incident in incidents
    }

    identifiant = f"INC{prochain:03d}"

    while identifiant in identifiants_existants:
        prochain += 1
        identifiant = f"INC{prochain:03d}"

    return identifiant


def creer_incident(incidents, declarant, categorie, description, priorite):
    declarant = _verifier_champ(declarant, "déclarant")
    categorie = _verifier_champ(categorie, "catégorie")
    description = _verifier_champ(description, "description")
    priorite = _verifier_champ(priorite, "priorité")

    if categorie not in CATEGORIES_AUTORISEES:
        raise ValueError("Catégorie non autorisée.")

    if priorite not in PRIORITES_AUTORISEES:
        raise ValueError("Priorité non autorisée.")

    nouvel_incident = {
        "identifiant": _generer_identifiant(incidents),
        "declarant": declarant,
        "categorie": categorie,
        "description": description,
        "priorite": priorite,
        "date_creation": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "statut": "Nouveau"
    }

    incidents.append(nouvel_incident)

    return nouvel_incident


def afficher_incidents(incidents):
    return list(incidents)


def consulter_incident(incidents, identifiant):
    identifiant = _verifier_champ(identifiant, "identifiant")

    for incident in incidents:
        if incident["identifiant"] == identifiant:
            return incident

    return None


def rechercher_incidents(incidents, terme):
    terme = _verifier_champ(terme, "terme de recherche").casefold()

    champs = (
        "identifiant",
        "declarant",
        "categorie",
        "description"
    )

    resultats = []

    for incident in incidents:
        for champ in champs:
            valeur = str(incident.get(champ, ""))

            if terme in valeur.casefold():
                resultats.append(incident)
                break

    return resultats


def filtrer_par_statut(incidents, statut):
    statut = _verifier_champ(statut, "statut")

    if statut not in STATUTS_AUTORISES:
        raise ValueError("Statut non autorisé.")

    return [
        incident
        for incident in incidents
        if incident["statut"] == statut
    ]


def trier_par_priorite(incidents):
    return sorted(
        incidents,
        key=lambda incident: ORDRE_PRIORITES.get(
            incident["priorite"],
            len(ORDRE_PRIORITES)
        )
    )
=======
>>>>>>> Stashed changes
