from src.statistiques import calculer_statistiques


def test_calcul_des_cinq_indicateurs():
    registre = [
        {"statut": "Nouveau", "priorite": "Urgente"},
        {"statut": "En cours", "priorite": "Normale"},
        {"statut": "Nouveau", "priorite": "Faible"},
        {"statut": "Résolu", "priorite": "Urgente"},
    ]
    assert calculer_statistiques(registre) == {
        "total": 4, "nouveaux": 2, "en_cours": 1, "resolus": 1, "urgents": 2
    }


def test_statistiques_sans_incident():
    assert calculer_statistiques([]) == {
        "total": 0, "nouveaux": 0, "en_cours": 0, "resolus": 0, "urgents": 0
    }
