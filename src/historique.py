"""Enregistrement et consultation de l'historique des opérations."""
from datetime import datetime


def enregistrer_operation(historique, identifiant, operation, date_operation=None):
    if not str(identifiant).strip() or not str(operation).strip():
        raise ValueError("L'identifiant et l'opération sont obligatoires.")
    evenement = {
        "identifiant": str(identifiant).strip().upper(),
        "operation": str(operation).strip(),
        "date_operation": date_operation or datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    historique.append(evenement)
    return evenement


def obtenir_historique_incident(historique, identifiant):
    code = str(identifiant).strip().upper()
    return [e for e in historique if e["identifiant"] == code]


def obtenir_dernieres_operations(historique, limite=10):
    if limite < 0:
        raise ValueError("La limite ne peut pas être négative.")
    return list(reversed(historique[-limite:])) if limite else []


# Alias simples utilisés dans certains appels/documentations.
historique_incident = obtenir_historique_incident
dernieres_operations = obtenir_dernieres_operations
