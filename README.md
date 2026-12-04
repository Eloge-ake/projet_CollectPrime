# projet_CollectPrime
# HELP DESK - Gestion des incidents informatiques

Application en ligne de commande, écrite en **Python 3**, qui permet à un service informatique d'enregistrer, d'organiser, de suivre et de résoudre les incidents signalés par les collaborateurs.

Projet réalisé en équipe dans le cadre de clôture du cours *Développement efficace* (Licence 2 - Développement d'Applications).

## Objectifs

- Centraliser les incidents signalés.
- Faciliter leur identification et leur priorisation.
- Traiter les demandes dans l'ordre de prise en charge.
- Suivre l'évolution de chaque incident.
- Conserver un historique des opérations.
- Fournir des indicateurs simples sur l'activité.

## Fonctionnalités

| Bloc | Fonctionnalités |
|---|---|
| Gestion des incidents | Enregistrer, lister, consulter par identifiant, rechercher, filtrer par statut, trier par priorité |
| Traitement | File d'attente (premier arrivé, premier servi), prise en charge du prochain incident, changement de statut, résolution |
| Historique | Enregistrement automatique des opérations, historique d'un incident, dernières opérations |
| Tableau de bord | Total, nouveaux, en cours, résolus, urgents |

## Un incident

Chaque incident contient 7 champs :

| Champ | Valeurs |
|---|---|
| `identifiant` | Code unique (ex. `INC001`) |
| `declarant` | Nom de la personne qui signale |
| `categorie` | Matériel, Logiciel, Réseau, Autre |
| `description` | Texte du problème |
| `priorite` | Faible, Normale, Urgente |
| `date_creation` | Format `AAAA-MM-JJ HH:MM` |
| `statut` | Nouveau, En cours, Résolu |

## Prérequis

- Python 3 installé (vérifier avec `python --version`, ou `py --version` sous Windows)
- Git
- pytest, uniquement pour lancer les tests

## Installation

```bash
git clone https://github.com/Eloge-ake/projet_CollectPrime.git
cd projet_CollectPrime
pip install -r requirements.txt
```

## Utilisation

Lancer l'application :

```bash
python -m src.main
```

Sous Windows, si `python` n'est pas reconnu : `py -m src.main`.

La commande se lance **depuis la racine du projet** (le dossier `projet_CollectPrime`), pas depuis le dossier `src`.

Au démarrage, les incidents du fichier `src/donnees_initiales.py` sont chargés (3 incidents d'exemple). Un menu numéroté permet ensuite d'accéder aux fonctionnalités ; saisir le numéro voulu puis suivre les questions affichées. `0` quitte l'application.

```
1. Enregistrer un incident      7. Prendre en charge le prochain
2. Lister les incidents         8. Changer le statut d'un incident
3. Consulter un incident        9. Résoudre un incident
4. Rechercher un incident      10. Historique d'un incident
5. Filtrer par statut          11. Dernières opérations
6. Voir la file d'attente      12. Tableau de bord
0. Quitter
```

### Exemple de parcours

1. Option `1` : enregistrer un incident (identifiant, déclarant, catégorie, description, priorité). Il est créé avec le statut « Nouveau » et placé à la fin de la file d'attente.
2. Option `7` : le technicien prend en charge le premier incident de la file ; son statut devient « En cours ».
3. Option `9` : l'incident est marqué « Résolu ».
4. Option `10` : consulter l'historique de l'incident (création, prise en charge, résolution).
5. Option `12` : afficher le tableau de bord.

## Règles de gestion principales

- Chaque incident a un **identifiant unique** ; les informations obligatoires doivent être renseignées.
- Les valeurs de **catégorie**, **priorité** et **statut** sont limitées aux valeurs autorisées.
- Un incident inexistant ne peut être ni modifié ni traité.
- Seuls les incidents **en attente** (statut « Nouveau ») peuvent être pris en charge.
- La file d'attente respecte l'**ordre d'arrivée** ; une file vide ne provoque pas d'erreur.
- Un incident **résolu** n'est jamais traité comme un nouvel incident.
- Toute opération importante est enregistrée dans l'historique.
- Les indicateurs reflètent l'état réel des incidents.

## Organisation du projet

```text
projet_CollectPrime/
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── incidents.py
│   ├── traitement.py
│   ├── historique.py
│   ├── statistiques.py
│   └── donnees_initiales.py
├── tests/
│   ├── __init__.py
│   ├── test_incidents.py
│   ├── test_traitement.py
│   ├── test_historique.py
│   └── test_statistiques.py
└── docs/
    ├── cahier_des_charges.md
    └── choix_techniques.md
```

| Fichier | Rôle |
|---|---|
| `src/main.py` | Point d'entrée et menu principal |
| `src/incidents.py` | Création, consultation, recherche, filtre et tri des incidents |
| `src/traitement.py` | File d'attente et évolution du statut |
| `src/historique.py` | Enregistrement et consultation des opérations |
| `src/statistiques.py` | Indicateurs du tableau de bord |
| `src/donnees_initiales.py` | Jeu de données de départ |
| `tests/` | Tests automatisés pytest |
| `docs/choix_techniques.md` | Architecture et choix techniques |

## Tests

Depuis la racine du projet :

```bash
pytest           # lancer tous les tests
pytest -v        # afficher le détail de chaque test
pytest -k statut # lancer les tests dont le nom contient « statut »
```

Le rapport de tests (cas testés, résultats obtenus, anomalies identifiées) est joint au dépôt.

## Limites de cette version

- Les données sont conservées **en mémoire** : elles sont perdues à la fermeture du programme.
- Pas de base de données, pas d'interface graphique, pas de gestion des utilisateurs.

## Équipe

| Pôle | Membres |
|---|---|
| Chef de projet | ADJRA Kokouvi Eloge |
| Conception | AMEGNINOU Amélie Gladys, GLEY K. Ferdinaud, N'SOUKPOE Adjori Déla Honorine, YAMBA Malik Kevin |
| Développement A (incidents) | ADANGBE K. Azanie L, AWOUDI Aquilas, KONGO Clementine |
| Développement B (traitement) | AKPE Kodjo Seigneur, KELOUFAI Essotome, SEMEGLO Koffi Edouardo |
| Développement C (historique et statistiques) | DJOBO Adjo Rebecca Dorcas, MASSEGBE H.A. Yannick, OKEZIE E. Blessing |
| Tests et qualité | AGBO Yao. Arsène, AMETONOU Akouvi Tracy, KOMLAN Koffigan Esseh Nathaniel, KOSSI Lotier Freddy, PIO Ibrahim |
| Intégration et livraison | KEKEY A. Gabriella Benedicte, MIHEHOUN Aniel Sandrine K. P |
