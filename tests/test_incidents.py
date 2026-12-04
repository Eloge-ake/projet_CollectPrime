import pytest
from src.incidents import (ajouter_incident, consulter_incident, filtrer_par_statut,
                           modifier_statut, rechercher_incidents, trier_par_priorite)


def incident(code="INC100", **modifications):
    donnees = {"identifiant": code, "declarant": "Testeur", "categorie": "Réseau",
               "description": "Connexion impossible", "priorite": "Normale",
               "date_creation": "2026-12-03 10:00", "statut": "Nouveau"}
    donnees.update(modifications)
    return donnees


def test_creation_incident_valide():
    registre = []
    assert ajouter_incident(registre, incident())["identifiant"] == "INC100"
    assert len(registre) == 1


def test_refus_identifiant_duplique():
    with pytest.raises(ValueError, match="existe déjà"):
        ajouter_incident([incident()], incident())


def test_refus_champ_obligatoire_absent():
    with pytest.raises(ValueError, match="description"):
        ajouter_incident([], incident(description=" "))


def test_refus_categorie_priorite_et_statut_invalides():
    for modifs, message in [({"categorie": "Téléphonie"}, "Catégorie"),
                            ({"priorite": "Critique"}, "Priorité"),
                            ({"statut": "Bloqué"}, "Statut")]:
        with pytest.raises(ValueError, match=message):
            ajouter_incident([], incident(**modifs))


def test_refus_date_invalide():
    with pytest.raises(ValueError, match="date"):
        ajouter_incident([], incident(date_creation="01/12/2026"))


def test_consulter_rechercher_et_filtrer():
    registre = [incident(), incident("INC101", statut="En cours")]
    assert consulter_incident(registre, "inc100") is registre[0]
    assert len(rechercher_incidents(registre, "connexion")) == 2
    assert len(filtrer_par_statut(registre, "Nouveau")) == 1
    assert consulter_incident(registre, "INC999") is None


def test_tri_par_priorite():
    registre = [incident("INC1", priorite="Faible"), incident("INC2", priorite="Urgente")]
    assert trier_par_priorite(registre)[0]["identifiant"] == "INC2"


def test_modification_statut_et_historique():
    registre, journal = [incident()], []
    modifier_statut(registre, "INC100", "En cours", journal)
    assert registre[0]["statut"] == "En cours"
    assert len(journal) == 1


def test_refus_modification_invalide_ou_introuvable():
    with pytest.raises(ValueError):
        modifier_statut([incident()], "INC100", "Inconnu")
    with pytest.raises(ValueError, match="introuvable"):
        modifier_statut([], "INC999", "En cours")
