from datetime import datetime

historique = [
    {
        "identifiant": "INC001",
        "operation": "Création",
        "date": "2026-12-01 08:15"
    },
    {
        "identifiant": "INC001",
        "operation": "Prise en charge",
        "date": "2026-12-01 09:00"
    }
]


def enregistrer_operation(identifiant, operation):
    date_operation = datetime.now().strftime("%d/%m/%Y %H:%M")

    historique.append({
        "identifiant": identifiant,
        "operation": operation,
        "date": date_operation
    })


def consulter_historique(identifiant):
    trouve = False

    for operation in historique:
        if operation["identifiant"] == identifiant:
            print(operation)
            trouve = True

    if not trouve:
        print("Aucun historique trouvé pour cet incident.")


def afficher_dernieres_operations():
    dernieres = historique[-5:]

    for operation in dernieres:
        print(operation)