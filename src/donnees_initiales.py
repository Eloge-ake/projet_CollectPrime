"""Jeu de données initial fourni pour démarrer HELP DESK."""
from copy import deepcopy

incidents = [
    {
        "identifiant": "INC001",
        "declarant": "Ama",
        "categorie": "Réseau",
        "description": "Impossible de se connecter au réseau Wi-Fi.",
        "priorite": "Urgente",
        "date_creation": "2026-12-01 08:15",
        "statut": "Nouveau"
    },
    {
        "identifiant": "INC002",
        "declarant": "Kossi",
        "categorie": "Logiciel",
        "description": "Le logiciel de gestion commerciale se ferme lors de l'enregistrement d'une facture.",
        "priorite": "Normale",
        "date_creation": "2026-12-01 09:40",
        "statut": "En cours"
    },
    {
        "identifiant": "INC003",
        "declarant": "Afi",
        "categorie": "Matériel",
        "description": "Le clavier de l'ordinateur ne répond plus correctement.",
        "priorite": "Faible",
        "date_creation": "2026-12-02 10:20",
        "statut": "Nouveau"
    }
]


def charger_donnees_initiales():
    """Retourne une copie pour garder la liste de référence intacte."""
    return deepcopy(incidents)
