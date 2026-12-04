# **CAHIER DES CHARGES**

## **Projet HELP DESK — Application de gestion des incidents informatiques**

**Projet pédagogique :** Développement efficace  
**Langage :** Python 3  
**Mode de réalisation :** Travail collaboratif avec Git et GitHub  
**Durée de la simulation :** 2 heures

## **1. Présentation du projet**

### **1.1. Contexte**

Une entreprise dispose d'un service informatique chargé d'assurer le bon fonctionnement des équipements, logiciels et infrastructures numériques utilisés par ses collaborateurs.

Au quotidien, les employés rencontrent différents problèmes informatiques : panne d'ordinateur, dysfonctionnement d'un logiciel, problème de connexion Internet, difficulté d'accès à un service ou encore perte de données.

Actuellement, les collaborateurs signalent ces incidents par téléphone, par message ou directement auprès des techniciens. Cette organisation présente plusieurs insuffisances :

- Certaines demandes sont oubliées ou ne sont pas prises en compte.

- Il est difficile de connaître l'état d'avancement d'un incident.

- Les demandes urgentes ne sont pas toujours identifiées rapidement.

- Aucun historique centralisé des interventions n'est disponible.

- Le responsable informatique ne dispose pas d'une vision globale de l'activité du service.

Pour améliorer l'organisation du service informatique, la direction souhaite mettre en place une application simple de gestion des incidents.

### **1.2. Présentation de la solution attendue**

Le projet consiste à développer **HELP DESK**, une application permettant d'enregistrer, de suivre, de traiter et de consulter les incidents informatiques signalés par les collaborateurs.

L'application devra faciliter le travail des techniciens et permettre au responsable informatique de suivre l'activité du service.

La première version sera développée en Python 3. Elle fonctionnera en ligne de commande et utilisera des structures de données en mémoire. La mise en place d'une base de données ou d'une interface graphique n'est pas exigée.

## **2. Objectifs du projet**

L'application devra répondre aux objectifs suivants :

1.  Centraliser les incidents informatiques signalés par les collaborateurs.

2.  Faciliter l'identification et la priorisation des demandes.

3.  Organiser le traitement des incidents selon leur ordre de prise en charge.

4.  Assurer le suivi de l'évolution de chaque incident.

5.  Conserver un historique des opérations réalisées.

6.  Fournir des indicateurs simples sur l'activité du service informatique.

7.  Garantir la fiabilité des opérations grâce à des contrôles et des tests.

## **3. Périmètre fonctionnel**

### **3.1. Gestion des incidents**

L'application doit permettre de créer et de gérer des incidents informatiques.

Chaque incident doit comporter au minimum les informations suivantes :

|                  |                                                |
|------------------|------------------------------------------------|
| **Champ**        | **Description**                                |
| Identifiant      | Code unique permettant d'identifier l'incident |
| Déclarant        | Nom du collaborateur ayant signalé le problème |
| Catégorie        | Nature du problème rencontré                   |
| Description      | Explication du problème signalé                |
| Priorité         | Niveau d'urgence de l'incident                 |
| Date de création | Date et heure d'enregistrement                 |
| Statut           | État actuel de l'incident                      |

Les catégories proposées sont :

- Matériel ;

- Logiciel ;

- Réseau ;

- Autre.

Les niveaux de priorité sont :

- Faible ;

- Normale ;

- Urgente.

Les statuts possibles sont :

- Nouveau ;

- En cours ;

- Résolu.

**Fonctionnalités attendues :**

- Enregistrer un nouvel incident.

- Afficher la liste des incidents.

- Consulter les informations d'un incident à partir de son identifiant.

- Rechercher un incident.

- Filtrer les incidents selon leur statut.

- Trier les incidents selon leur niveau de priorité.

### **3.2. Gestion du traitement des incidents**

L'application doit permettre aux techniciens de prendre en charge les incidents à traiter.

Les incidents nouvellement enregistrés doivent être organisés dans une file d'attente.

Le traitement doit respecter le principe suivant : **le premier incident placé dans la file est le premier incident pris en charge**.

**Fonctionnalités attendues :**

- Ajouter les nouveaux incidents à la file d'attente.

- Consulter les incidents en attente.

- Prendre en charge le prochain incident.

- Faire évoluer le statut d'un incident.

- Marquer un incident comme résolu.

- Consulter les incidents en cours de traitement.

### **3.3. Historique des opérations**

L'application doit conserver une trace des principales opérations effectuées sur les incidents.

Les événements à enregistrer comprennent notamment :

- La création d'un incident ;

- Sa prise en charge ;

- La modification de son statut ;

- Sa résolution.

Chaque opération enregistrée doit permettre d'identifier l'incident concerné, la nature de l'opération et la date à laquelle elle a été effectuée.

**Fonctionnalités attendues :**

- Enregistrer automatiquement les opérations importantes.

- Consulter l'historique d'un incident.

- Afficher les dernières opérations réalisées.

### **3.4. Tableau de bord**

L'application doit proposer une synthèse de l'activité du service informatique.

Les indicateurs minimums attendus sont :

- Nombre total d'incidents enregistrés ;

- Nombre d'incidents nouveaux ;

- Nombre d'incidents en cours ;

- Nombre d'incidents résolus ;

- Nombre d'incidents urgents.

Les résultats doivent être présentés de manière claire et compréhensible.

## **4. Règles de gestion**

Les règles suivantes doivent être respectées par l'application.

|               |                                                                                   |
|---------------|-----------------------------------------------------------------------------------|
| **Référence** | **Règle**                                                                         |
| RG01          | Chaque incident doit posséder un identifiant unique.                              |
| RG02          | Un incident ne peut pas être créé si les informations obligatoires sont absentes. |
| RG03          | La priorité doit appartenir aux valeurs autorisées.                               |
| RG04          | La catégorie doit appartenir aux valeurs autorisées.                              |
| RG05          | Le statut doit appartenir aux valeurs autorisées.                                 |
| RG06          | Un incident inexistant ne peut pas être modifié ou traité.                        |
| RG07          | Seuls les incidents en attente peuvent être pris en charge.                       |
| RG08          | Les incidents sont pris en charge selon l'ordre d'arrivée dans la file d'attente. |
| RG09          | Une file d'attente vide ne doit pas provoquer une erreur d'exécution.             |
| RG10          | Un incident résolu ne doit pas être traité comme un nouvel incident.              |
| RG11          | Toute opération importante doit être enregistrée dans l'historique.               |
| RG12          | Les indicateurs du tableau de bord doivent refléter l'état réel des incidents.    |

## **5. Contraintes techniques**

### **5.1. Environnement de développement**

Le développement devra respecter les contraintes suivantes :

- Langage de programmation : Python 3.

- Environnement de développement : Visual Studio Code ou équivalent.

- Gestion du code source : Git.

- Hébergement et collaboration : GitHub.

- Tests automatisés : pytest.

- Interface : ligne de commande.

### **5.2. Organisation du code**

L'application devra être organisée en modules distincts afin de faciliter le développement, la maintenance et les tests.

Les responsabilités pourront notamment être réparties entre les modules suivants :

|                 |                                                   |
|-----------------|---------------------------------------------------|
| **Module**      | **Responsabilité**                                |
| main.py         | Point d'entrée de l'application et menu principal |
| incidents.py    | Création, consultation et recherche des incidents |
| traitement.py   | Gestion de la file d'attente et du traitement     |
| historique.py   | Enregistrement et consultation des opérations     |
| statistiques.py | Calcul des indicateurs du tableau de bord         |

Cette organisation constitue une proposition de départ. Les équipes peuvent proposer une organisation différente, à condition de justifier leurs choix.

### **5.3. Structures de données**

Les équipes devront identifier et utiliser les structures de données adaptées aux différents besoins de l'application.

Elles devront notamment réfléchir à la représentation des incidents, à leur recherche, à leur classement, à leur traitement et à la conservation de leur historique.

Le choix des structures devra être justifié en fonction des opérations à effectuer et de leurs performances.

Il n'est pas demandé d'utiliser toutes les structures de données étudiées en cours. La pertinence du choix est plus importante que leur nombre.

### **5.4. Qualité du code**

Le code développé devra respecter les principes suivants :

- Modularité et séparation des responsabilités ;

- Réutilisation des fonctions ;

- Limitation des répétitions de code ;

- Nommage explicite des variables et fonctions ;

- Gestion appropriée des exceptions ;

- Validation des données saisies ;

- Lisibilité et facilité de maintenance.

## **6. Tests et gestion des erreurs**

L'application devra être testée avant sa livraison.

Les équipes de test devront notamment vérifier les situations suivantes :

|                                           |                                                          |
|-------------------------------------------|----------------------------------------------------------|
| **Situation**                             | **Comportement attendu**                                 |
| Création d'un incident valide             | L'incident est enregistré.                               |
| Création avec un identifiant déjà utilisé | L'application refuse la création.                        |
| Création sans description                 | Un message explicatif est affiché.                       |
| Recherche d'un identifiant inexistant     | Un message indique que l'incident est introuvable.       |
| Traitement d'une file vide                | L'application affiche un message approprié sans planter. |
| Modification avec un statut invalide      | L'application refuse la modification.                    |
| Résolution d'un incident                  | Le statut passe à « Résolu ».                            |
| Consultation de l'historique              | Les opérations enregistrées sont affichées.              |

Les tests devront être automatisés autant que possible avec **pytest**.

Les équipes devront également vérifier qu'une modification apportée au programme ne dégrade pas les fonctionnalités qui fonctionnaient auparavant. Il s'agit de réaliser des tests de non-régression.

## **7. Performance et optimisation**

L'application devra être suffisamment efficace pour traiter un volume important d'incidents.

Les équipes devront :

- Identifier les opérations susceptibles de devenir coûteuses lorsque le nombre d'incidents augmente.

- Mesurer le temps d'exécution d'au moins une opération pertinente.

- Identifier une éventuelle inefficacité.

- Proposer une amélioration lorsque cela est justifié.

- Comparer les performances avant et après optimisation.

Les mesures devront être réalisées à l'aide des outils Python étudiés en cours, notamment timeit ou cProfile, selon la pertinence de leur utilisation.

Toute optimisation devra préserver le comportement fonctionnel de l'application.

## **8. Travail collaboratif avec Git et GitHub**

Le projet sera réalisé en équipe à travers un dépôt GitHub commun.

Les participants devront utiliser les fonctionnalités de collaboration étudiées :

- Gestion d'un dépôt distant ;

- Création et utilisation de branches ;

- Commits réguliers et explicites ;

- Partage et récupération des modifications ;

- Pull Requests ;

- Relecture du code ;

- Résolution des conflits ;

- Intégration des différentes fonctionnalités.

Le dépôt devra conserver une trace des contributions de chaque membre de l'équipe.

Les modifications ne devront pas être réalisées directement sur la branche principale sans validation.

## **9. Livrables attendus**

À la fin du projet, l'équipe devra fournir :

|                         |                                                                      |
|-------------------------|----------------------------------------------------------------------|
| **Livrable**            | **Contenu attendu**                                                  |
| Code source             | Application Python fonctionnelle et organisée en modules             |
| Tests automatisés       | Fichiers de tests réalisés avec pytest                               |
| Dépôt GitHub            | Historique des commits, branches et Pull Requests                    |
| README                  | Présentation du projet, instructions d'installation et d'utilisation |
| Documentation technique | Présentation de l'architecture et des principaux choix techniques    |
| Rapport de tests        | Cas testés, résultats obtenus et anomalies identifiées               |
| Démonstration           | Présentation des fonctionnalités réalisées au client                 |

Les livrables devront être accessibles depuis le dépôt GitHub du projet.

## **10. Critères de réception du projet**

La solution sera considérée comme recevable si les conditions suivantes sont remplies :

1.  Les fonctionnalités essentielles de gestion des incidents sont opérationnelles.

2.  Les règles de gestion sont respectées.

3.  Les erreurs courantes sont correctement prises en charge.

4.  Les principales fonctionnalités disposent de tests automatisés.

5.  Le code est organisé et compréhensible.

6.  Les contributions sont visibles dans le dépôt GitHub.

7.  Les choix techniques sont expliqués et justifiés.

8.  L'équipe est capable de présenter et de démontrer sa solution.

La réception portera également sur la capacité de l'équipe à expliquer les limites de la version livrée et les améliorations qui pourraient être apportées.

## **11. Évolutions envisageables**

Les fonctionnalités suivantes ne sont pas obligatoires pour la première version, mais pourront être proposées comme perspectives d'évolution :

- Mise en place d'une interface graphique ;

- Intégration d'une base de données ;

- Gestion des utilisateurs et des rôles ;

- Affectation automatique des incidents aux techniciens ;

- Notifications lors de la création ou de la résolution d'un incident ;

- Production de rapports statistiques avancés ;

- Conservation des données après fermeture de l'application.

## **12. Modalités de réalisation**

Le projet sera réalisé dans le cadre d'une simulation de prestation informatique.

L'équipe de développement devra travailler à partir du présent cahier des charges, organiser les responsabilités, répartir les tâches, produire une première version fonctionnelle et présenter le résultat au client.

Le client pourra demander des précisions, signaler des anomalies ou formuler de nouvelles exigences au cours de la réalisation.

Les équipes devront être capables de prendre en compte ces demandes, d'évaluer leurs conséquences et d'adapter leur travail sans compromettre la stabilité de l'application.

**L'objectif final n'est pas uniquement de produire du code, mais de démontrer une démarche de développement structurée, collaborative, testée et justifiée techniquement.**
