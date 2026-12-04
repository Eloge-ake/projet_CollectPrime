import pytest

from src.donnees_initiales import incidents as donnees_initiales

from src.incidents import (
    creer_incident,
    afficher_incidents,
    consulter_incident,
    rechercher_incidents,
    filtrer_par_statut,
    trier_par_priorite
)


@pytest.fixture
def liste_incidents():
    return [incident.copy() for incident in donnees_initiales]


def test_afficher_incidents(liste_incidents):
    assert len(afficher_incidents(liste_incidents)) == 3


def test_creer_incident(liste_incidents):
    incident = creer_incident(
        liste_incidents,
        "Mawuli",
        "Réseau",
        "Connexion Internet indisponible.",
        "Urgente"
    )

    assert incident["identifiant"] == "INC004"
    assert incident["statut"] == "Nouveau"
    assert len(liste_incidents) == 4


def test_refuser_declarant_vide(liste_incidents):
    with pytest.raises(ValueError):
        creer_incident(
            liste_incidents,
            "",
            "Réseau",
            "Panne réseau",
            "Urgente"
        )


def test_refuser_categorie_invalide(liste_incidents):
    with pytest.raises(ValueError):
        creer_incident(
            liste_incidents,
            "Mawuli",
            "Électricité",
            "Panne",
            "Normale"
        )


def test_refuser_priorite_invalide(liste_incidents):
    with pytest.raises(ValueError):
        creer_incident(
            liste_incidents,
            "Mawuli",
            "Réseau",
            "Panne",
            "Haute"
        )


def test_consulter_incident(liste_incidents):
    incident = consulter_incident(liste_incidents, "INC002")

    assert incident["declarant"] == "Kossi"


def test_incident_inexistant(liste_incidents):
    assert consulter_incident(liste_incidents, "INC999") is None


def test_rechercher_incident(liste_incidents):
    resultats = rechercher_incidents(liste_incidents, "Wi-Fi")

    assert len(resultats) == 1
    assert resultats[0]["identifiant"] == "INC001"


def test_filtrer_statut(liste_incidents):
    resultats = filtrer_par_statut(liste_incidents, "Nouveau")

    assert len(resultats) == 2


def test_refuser_statut_invalide(liste_incidents):
    with pytest.raises(ValueError):
        filtrer_par_statut(liste_incidents, "En attente")


def test_trier_par_priorite(liste_incidents):
    resultats = trier_par_priorite(liste_incidents)

    assert [
        incident["priorite"] for incident in resultats
    ] == [
        "Urgente",
        "Normale",
        "Faible"
    ]