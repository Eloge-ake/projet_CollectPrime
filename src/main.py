# """Point d'entrée de HELP DESK : interface utilisateur en ligne de commande."""
# from datetime import datetime

# from .donnees_initiales import charger_donnees_initiales
# from .historique import enregistrer_operation, obtenir_historique_incident, obtenir_dernieres_operations
# from .incidents import (CATEGORIES, PRIORITES, STATUTS, ajouter_incident, consulter_incident,
#                         rechercher_incidents, filtrer_par_statut, trier_par_priorite, modifier_statut)
# from .traitement import FileAttenteIncidents, prendre_en_charge_prochain, resoudre_incident
# from .statistiques import afficher_statistiques


# def afficher_menu():
#     print("\n========== HELP DESK ==========")
#     print("1. Enregistrer un incident      7. Prendre en charge le prochain")
#     print("2. Lister les incidents         8. Changer le statut d'un incident")
#     print("3. Consulter un incident        9. Résoudre un incident")
#     print("4. Rechercher un incident      10. Historique d'un incident")
#     print("5. Filtrer par statut          11. Dernières opérations")
#     print("6. Voir la file d'attente      12. Tableau de bord")
#     print("0. Quitter")
#     print("===============================")


# def afficher_incident(incident):
#     if incident is None:
#         print("Incident introuvable.")
#         return
#     for champ, valeur in incident.items():
#         print(f"{champ.replace('_', ' ').capitalize()} : {valeur}")
#     print("-" * 45)


# def afficher_liste(liste):
#     if not liste:
#         print("Aucun incident à afficher.")
#         return
#     for i in liste:
#         print(f"{i['identifiant']} | {i['declarant']} | {i['categorie']} | {i['priorite']} | {i['statut']}")
#         print(f"  {i['description']}")


# def choisir_valeur(saisie, valeurs, nom):
#     choix = {v.casefold(): v for v in valeurs}
#     if saisie.strip().casefold() not in choix:
#         raise ValueError(f"{nom} invalide. Choix autorisés : {', '.join(valeurs)}.")
#     return choix[saisie.strip().casefold()]


# def executer_application():
#     incidents = charger_donnees_initiales()
#     historique = []
#     file_attente = FileAttenteIncidents(incidents)
#     for incident in incidents:
#         enregistrer_operation(historique, incident["identifiant"], "Incident chargé au démarrage",
#                               incident["date_creation"])

#     print("Bienvenue dans HELP DESK - Gestion des incidents informatiques.")
#     print(f"{len(incidents)} incidents de démonstration ont été chargés.")
#     while True:
#         afficher_menu()
#         try:
#             choix = input("Votre choix : ").strip()
#             if choix == "0":
#                 print("Fermeture de HELP DESK. Au revoir !")
#                 break
#             if choix == "1":
#                 code = input("Identifiant (ex. INC004) : ").strip().upper()
#                 declarant = input("Nom du déclarant : ").strip()
#                 categorie = choisir_valeur(input(f"Catégorie {CATEGORIES} : "), CATEGORIES, "Catégorie")
#                 description = input("Description : ").strip()
#                 priorite = choisir_valeur(input(f"Priorité {PRIORITES} : "), PRIORITES, "Priorité")
#                 incident = {
#                     "identifiant": code, "declarant": declarant, "categorie": categorie,
#                     "description": description, "priorite": priorite,
#                     "date_creation": datetime.now().strftime("%Y-%m-%d %H:%M"), "statut": "Nouveau",
#                 }
#                 ajouter_incident(incidents, incident, historique)
#                 file_attente.ajouter(code)
#                 print(f"Incident {code} enregistré et ajouté à la file d'attente.")
#             elif choix == "2":
#                 afficher_liste(trier_par_priorite(incidents))
#             elif choix == "3":
#                 afficher_incident(consulter_incident(incidents, input("Identifiant : ")))
#             elif choix == "4":
#                 afficher_liste(rechercher_incidents(incidents, input("Terme à rechercher : ")))
#             elif choix == "5":
#                 statut = choisir_valeur(input(f"Statut {STATUTS} : "), STATUTS, "Statut")
#                 afficher_liste(filtrer_par_statut(incidents, statut))
#             elif choix == "6":
#                 attente = file_attente.consulter()
#                 print("File vide." if not attente else "File FIFO : " + " -> ".join(attente))
#             elif choix == "7":
#                 incident = prendre_en_charge_prochain(incidents, file_attente, historique)
#                 print("Aucun incident en attente." if incident is None else
#                       f"Incident {incident['identifiant']} pris en charge.")
#             elif choix == "8":
#                 code = input("Identifiant : ").strip()
#                 statut = choisir_valeur(input(f"Nouveau statut {STATUTS} : "), STATUTS, "Statut")
#                 incident = modifier_statut(incidents, code, statut, historique)
#                 if statut == "Nouveau":
#                     file_attente.ajouter(code)
#                 print(f"Statut de {incident['identifiant']} : {incident['statut']}.")
#             elif choix == "9":
#                 incident = resoudre_incident(incidents, input("Identifiant à résoudre : "), historique)
#                 print(f"Incident {incident['identifiant']} marqué comme Résolu.")
#             elif choix == "10":
#                 code = input("Identifiant : ").strip()
#                 operations = obtenir_historique_incident(historique, code)
#                 if not operations:
#                     print("Aucune opération enregistrée pour cet incident.")
#                 for event in operations:
#                     print(f"{event['date_operation']} | {event['operation']}")
#             elif choix == "11":
#                 operations = obtenir_dernieres_operations(historique)
#                 if not operations:
#                     print("Aucune opération enregistrée.")
#                 for event in operations:
#                     print(f"{event['date_operation']} | {event['identifiant']} | {event['operation']}")
#             elif choix == "12":
#                 afficher_statistiques(incidents)
#             else:
#                 print("Choix invalide. Saisissez un numéro de 0 à 12.")
#         except ValueError as erreur:
#             print(f"Opération impossible : {erreur}")
#         except (EOFError, KeyboardInterrupt):
#             print("\nArrêt demandé. Au revoir !")
#             break


# def main():
#     executer_application()


# if __name__ == "__main__":
#     main()









































"""Point d'entrée de HELP DESK : interface utilisateur en ligne de commande."""
from datetime import datetime

from .donnees_initiales import charger_donnees_initiales

from .historique import (
    enregistrer_operation,
    obtenir_historique_incident,
    obtenir_dernieres_operations
)

from .incidents import (
    CATEGORIES,
    PRIORITES,
    STATUTS,
    construire_index_incidents,
    ajouter_incident,
    consulter_incident,
    rechercher_incidents,
    filtrer_par_statut,
    trier_par_priorite,
    modifier_statut
)

from .traitement import (
    FileAttenteIncidents,
    prendre_en_charge_prochain,
    resoudre_incident
)

from .statistiques import afficher_statistiques


# ==================================================
# AFFICHAGE DU MENU
# ==================================================

def afficher_menu():
    print("\n========== HELP DESK ==========")
    print("1. Enregistrer un incident      7. Prendre en charge le prochain")
    print("2. Lister les incidents         8. Changer le statut d'un incident")
    print("3. Consulter un incident        9. Résoudre un incident")
    print("4. Rechercher un incident      10. Historique d'un incident")
    print("5. Filtrer par statut          11. Dernières opérations")
    print("6. Voir la file d'attente      12. Tableau de bord")
    print("0. Quitter")
    print("===============================")


# ==================================================
# AFFICHAGE DES INCIDENTS
# ==================================================

def afficher_incident(incident):
    if incident is None:
        print("Incident introuvable.")
        return

    for champ, valeur in incident.items():
        print(f"{champ.replace('_', ' ').capitalize()} : {valeur}")

    print("-" * 45)


def afficher_liste(liste):
    if not liste:
        print("Aucun incident à afficher.")
        return

    for incident in liste:
        print(
            f"{incident['identifiant']} | "
            f"{incident['declarant']} | "
            f"{incident['categorie']} | "
            f"{incident['priorite']} | "
            f"{incident['statut']}"
        )
        print(f"  {incident['description']}")


# ==================================================
# VALIDATION DES SAISIES
# ==================================================

def choisir_valeur(saisie, valeurs, nom):
    choix = {v.casefold(): v for v in valeurs}

    if saisie.strip().casefold() not in choix:
        raise ValueError(
            f"{nom} invalide. Choix autorisés : {', '.join(valeurs)}."
        )

    return choix[saisie.strip().casefold()]


# ==================================================
# EXECUTION DE L'APPLICATION
# ==================================================

def executer_application():

    # Chargement des incidents
    incidents = charger_donnees_initiales()

    # Création du dictionnaire d'indexation
    index_incidents = construire_index_incidents(incidents)

    # Initialisation de l'historique
    historique = []

    # Initialisation de la file d'attente FIFO
    file_attente = FileAttenteIncidents(incidents)

    # Enregistrement des incidents chargés
    for incident in incidents:
        enregistrer_operation(
            historique,
            incident["identifiant"],
            "Incident chargé au démarrage",
            incident["date_creation"]
        )

    print("Bienvenue dans HELP DESK - Gestion des incidents informatiques.")
    print(f"{len(incidents)} incidents de démonstration ont été chargés.")

    while True:
        afficher_menu()

        try:
            choix = input("Votre choix : ").strip()

            # QUITTER
            if choix == "0":
                print("Fermeture de HELP DESK. Au revoir !")
                break

            # 1. ENREGISTRER UN INCIDENT
            elif choix == "1":

                code = input("Identifiant (ex. INC004) : ").strip().upper()
                declarant = input("Nom du déclarant : ").strip()

                categorie = choisir_valeur(
                    input(f"Catégorie {CATEGORIES} : "),
                    CATEGORIES,
                    "Catégorie"
                )

                description = input("Description : ").strip()

                priorite = choisir_valeur(
                    input(f"Priorité {PRIORITES} : "),
                    PRIORITES,
                    "Priorité"
                )

                incident = {
                    "identifiant": code,
                    "declarant": declarant,
                    "categorie": categorie,
                    "description": description,
                    "priorite": priorite,
                    "date_creation": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "statut": "Nouveau"
                }

                # Ajout dans la liste et mise à jour du dictionnaire
                ajouter_incident(
                    incidents,
                    incident,
                    historique,
                    index_incidents
                )

                # Ajout dans la file d'attente
                file_attente.ajouter(code)

                print(
                    f"Incident {code} enregistré et ajouté à la file d'attente."
                )

            # 2. LISTER LES INCIDENTS
            elif choix == "2":
                afficher_liste(trier_par_priorite(incidents))

            # 3. CONSULTER UN INCIDENT
            elif choix == "3":

                code = input("Identifiant : ")

                incident = consulter_incident(
                    incidents,
                    code,
                    index_incidents
                )

                afficher_incident(incident)

            # 4. RECHERCHER UN INCIDENT
            elif choix == "4":

                terme = input("Terme à rechercher : ")

                afficher_liste(
                    rechercher_incidents(incidents, terme)
                )

            # 5. FILTRER PAR STATUT
            elif choix == "5":

                statut = choisir_valeur(
                    input(f"Statut {STATUTS} : "),
                    STATUTS,
                    "Statut"
                )

                afficher_liste(
                    filtrer_par_statut(incidents, statut)
                )

            # 6. VOIR LA FILE D'ATTENTE
            elif choix == "6":

                attente = file_attente.consulter()

                print(
                    "File vide."
                    if not attente
                    else "File FIFO : " + " -> ".join(attente)
                )

            # 7. PRENDRE EN CHARGE LE PROCHAIN INCIDENT
            elif choix == "7":

                incident = prendre_en_charge_prochain(
                    incidents,
                    file_attente,
                    historique
                )

                print(
                    "Aucun incident en attente."
                    if incident is None
                    else f"Incident {incident['identifiant']} pris en charge."
                )

            # 8. CHANGER LE STATUT
            elif choix == "8":

                code = input("Identifiant : ").strip()

                statut = choisir_valeur(
                    input(f"Nouveau statut {STATUTS} : "),
                    STATUTS,
                    "Statut"
                )

                incident = modifier_statut(
                    incidents,
                    code,
                    statut,
                    historique,
                    index_incidents
                )

                if statut == "Nouveau":
                    file_attente.ajouter(code)

                print(
                    f"Statut de {incident['identifiant']} : "
                    f"{incident['statut']}."
                )

            # 9. RESOUDRE UN INCIDENT
            elif choix == "9":

                code = input("Identifiant à résoudre : ")

                incident = resoudre_incident(
                    incidents,
                    code,
                    historique
                )

                print(
                    f"Incident {incident['identifiant']} marqué comme Résolu."
                )

            # 10. HISTORIQUE D'UN INCIDENT
            elif choix == "10":

                code = input("Identifiant : ").strip()

                operations = obtenir_historique_incident(
                    historique,
                    code
                )

                if not operations:
                    print("Aucune opération enregistrée pour cet incident.")

                for event in operations:
                    print(
                        f"{event['date_operation']} | "
                        f"{event['operation']}"
                    )

            # 11. DERNIERES OPERATIONS
            elif choix == "11":

                operations = obtenir_dernieres_operations(historique)

                if not operations:
                    print("Aucune opération enregistrée.")

                for event in operations:
                    print(
                        f"{event['date_operation']} | "
                        f"{event['identifiant']} | "
                        f"{event['operation']}"
                    )

            # 12. TABLEAU DE BORD
            elif choix == "12":
                afficher_statistiques(incidents)

            else:
                print("Choix invalide. Saisissez un numéro de 0 à 12.")

        except ValueError as erreur:
            print(f"Opération impossible : {erreur}")

        except (EOFError, KeyboardInterrupt):
            print("\nArrêt demandé. Au revoir !")
            break


# ==================================================
# POINT D'ENTREE
# ==================================================

def main():
    executer_application()


if __name__ == "__main__":
    main()
