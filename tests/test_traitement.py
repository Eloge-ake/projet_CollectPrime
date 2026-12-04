import pytest
from src.traitement import FileAttenteIncidents, prendre_en_charge_prochain, resoudre_incident


def incident(code, statut="Nouveau"):
    return {"identifiant": code, "declarant": "A", "categorie": "Autre",
            "description": "Test", "priorite": "Normale",
            "date_creation": "2026-12-03 10:00", "statut": statut}


def test_fifo_premier_arrive_premier_servi():
    file = FileAttenteIncidents()
    file.ajouter("INC001"); file.ajouter("INC002")
    assert file.retirer_prochain() == "INC001"
    assert file.retirer_prochain() == "INC002"


def test_file_vide_ne_provoque_pas_erreur():
    file = FileAttenteIncidents()
    assert file.retirer_prochain() is None
    assert file.est_vide()


def test_initialisation_file_seulement_incidents_nouveaux():
    file = FileAttenteIncidents([incident("INC1"), incident("INC2", "En cours")])
    assert file.consulter() == ["INC1"]


def test_prise_en_charge_statut_et_historique():
    registre, journal = [incident("INC001"), incident("INC002")], []
    pris = prendre_en_charge_prochain(registre, FileAttenteIncidents(registre), journal)
    assert pris["identifiant"] == "INC001"
    assert pris["statut"] == "En cours"
    assert journal[0]["operation"] == "Incident pris en charge"


def test_resolution_incident():
    registre, journal = [incident("INC1", "En cours")], []
    assert resoudre_incident(registre, "INC1", journal)["statut"] == "Résolu"
    assert journal


def test_refus_double_resolution_et_incident_absent():
    registre = [incident("INC1", "Résolu")]
    with pytest.raises(ValueError, match="déjà résolu"):
        resoudre_incident(registre, "INC1")
    with pytest.raises(ValueError, match="introuvable"):
        resoudre_incident([], "INC999")
