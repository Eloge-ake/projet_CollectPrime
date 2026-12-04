import pytest
from src.historique import (enregistrer_operation, obtenir_historique_incident,
                            obtenir_dernieres_operations)


def test_enregistrer_operation():
    journal = []
    event = enregistrer_operation(journal, "inc001", "Incident créé", "2026-12-03 10:00")
    assert event["identifiant"] == "INC001"
    assert len(journal) == 1


def test_historique_filtre_par_incident():
    journal = []
    enregistrer_operation(journal, "INC001", "Création", "2026-12-01 08:15")
    enregistrer_operation(journal, "INC002", "Création", "2026-12-01 09:40")
    assert len(obtenir_historique_incident(journal, "inc001")) == 1


def test_dernieres_operations_plus_recentes_en_premier():
    journal = []
    enregistrer_operation(journal, "INC001", "Création", "2026-12-01 08:15")
    enregistrer_operation(journal, "INC001", "Prise en charge", "2026-12-01 09:00")
    assert obtenir_dernieres_operations(journal, 1)[0]["operation"] == "Prise en charge"


def test_validations_historique():
    with pytest.raises(ValueError):
        enregistrer_operation([], "", "Création")
    with pytest.raises(ValueError):
        obtenir_dernieres_operations([], -1)
