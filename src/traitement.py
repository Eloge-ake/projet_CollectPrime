# """File d'attente FIFO et traitement des incidents."""
# from collections import deque


# class FileAttenteIncidents:
#     """File FIFO : le premier incident ajouté est le premier retiré."""
#     def __init__(self, liste_incidents=None):
#         self._file = deque()
#         self._codes = set()
#         for incident in (liste_incidents or []):
#             if incident.get("statut") == "Nouveau":
#                 self.ajouter(incident["identifiant"])

#     def ajouter(self, identifiant):
#         code = str(identifiant).strip().upper()
#         if not code:
#             raise ValueError("L'identifiant est obligatoire.")
#         if code not in self._codes:
#             self._file.append(code)
#             self._codes.add(code)
#         return code

#     def retirer_prochain(self):
#         if not self._file:
#             return None
#         code = self._file.popleft()
#         self._codes.remove(code)
#         return code

#     def consulter(self):
#         return list(self._file)

#     def est_vide(self):
#         return not self._file

#     def __len__(self):
#         return len(self._file)


# def prendre_en_charge_prochain(liste_incidents, file_attente, historique=None):
#     while not file_attente.est_vide():
#         code = file_attente.retirer_prochain()
#         incident = next((i for i in liste_incidents if i["identifiant"].upper() == code), None)
#         if incident is None or incident["statut"] != "Nouveau":
#             continue
#         incident["statut"] = "En cours"
#         if historique is not None:
#             from .historique import enregistrer_operation
#             enregistrer_operation(historique, code, "Incident pris en charge")
#         return incident
#     return None


# def resoudre_incident(liste_incidents, identifiant, historique=None):
#     code = str(identifiant).strip().upper()
#     incident = next((i for i in liste_incidents if i["identifiant"].upper() == code), None)
#     if incident is None:
#         raise ValueError(f"Incident {code} introuvable.")
#     if incident["statut"] == "Résolu":
#         raise ValueError("Cet incident est déjà résolu.")
#     ancien = incident["statut"]
#     incident["statut"] = "Résolu"
#     if historique is not None:
#         from .historique import enregistrer_operation
#         enregistrer_operation(historique, code, f"Incident résolu (statut précédent : {ancien})")
#     return incident























"""File d'attente FIFO et traitement des incidents."""
from collections import deque


class FileAttenteIncidents:
    """File FIFO : le premier incident ajouté est le premier retiré."""

    def __init__(self, liste_incidents=None):
        self._file = deque()
        self._codes = set()

        for incident in (liste_incidents or []):
            if incident.get("statut") == "Nouveau":
                self.ajouter(incident["identifiant"])

    def ajouter(self, identifiant):
        code = str(identifiant).strip().upper()

        if not code:
            raise ValueError("L'identifiant est obligatoire.")

        if code not in self._codes:
            self._file.append(code)
            self._codes.add(code)

        return code

    def retirer_prochain(self):
        if not self._file:
            return None

        code = self._file.popleft()
        self._codes.remove(code)

        return code

    def consulter(self):
        return list(self._file)

    def est_vide(self):
        return not self._file

    def __len__(self):
        return len(self._file)


# ==================================================
# RECHERCHE OPTIMISEE D'UN INCIDENT
# ==================================================

def _rechercher_incident(liste_incidents, identifiant, index=None):
    """Recherche un incident dans l'index ou dans la liste."""

    code = str(identifiant).strip().upper()

    if index is not None:
        return index.get(code)

    # Compatibilité avec les anciens appels
    return next(
        (
            incident
            for incident in liste_incidents
            if incident["identifiant"].upper() == code
        ),
        None
    )


# ==================================================
# PRISE EN CHARGE DU PROCHAIN INCIDENT
# ==================================================

def prendre_en_charge_prochain(
    liste_incidents,
    file_attente,
    historique=None,
    index=None
):
    """Prend en charge le premier incident valide de la file FIFO."""

    while not file_attente.est_vide():

        code = file_attente.retirer_prochain()

        # Recherche directe grâce au dictionnaire
        incident = _rechercher_incident(
            liste_incidents,
            code,
            index
        )

        # Ignorer les incidents inexistants ou déjà traités
        if incident is None or incident["statut"] != "Nouveau":
            continue

        # Changement de statut
        incident["statut"] = "En cours"

        if historique is not None:
            from .historique import enregistrer_operation

            enregistrer_operation(
                historique,
                code,
                "Incident pris en charge"
            )

        return incident

    return None


# ==================================================
# RESOLUTION D'UN INCIDENT
# ==================================================

def resoudre_incident(
    liste_incidents,
    identifiant,
    historique=None,
    index=None
):
    """Marque un incident comme résolu."""

    code = str(identifiant).strip().upper()

    # Recherche optimisée
    incident = _rechercher_incident(
        liste_incidents,
        code,
        index
    )

    if incident is None:
        raise ValueError(f"Incident {code} introuvable.")

    if incident["statut"] == "Résolu":
        raise ValueError("Cet incident est déjà résolu.")

    ancien = incident["statut"]

    incident["statut"] = "Résolu"

    if historique is not None:
        from .historique import enregistrer_operation

        enregistrer_operation(
            historique,
            code,
            f"Incident résolu (statut précédent : {ancien})"
        )

    return incident
