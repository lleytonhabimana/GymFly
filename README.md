# API GymFly

## Description

Ce projet a pour but de concevoir et développer une API REST pour un service de gym public urbain.

Le service permet de gérer plusieurs succursales ainsi que leurs membres, abonnements, employés, coachs, cours, réservations, salles, équipements et interventions.

L'API constitue le cœur du système. Elle centralise les données et les règles nécessaires au fonctionnement du service et permet aux différentes applications de l'écosystème d'interagir entre elles.

---

## Fonctionnement du service

Le système doit notamment permettre de gérer :

* les succursales;
* les salles de chaque succursale;
* les membres et leur statut;
* les invités et membres de famille accompagnant un membre;
* les abonnements et leur période de validité;
* les coachs;
* les entraîneurs privés;
* les kinésiologues;
* les cours et leur capacité;
* les réservations et les annulations;
* les équipements de gym;
* l'état des équipements;
* l'historique d'entretien et de réparation des équipements;
* les interventions concernant le bâtiment et ses infrastructures;
* les différents employés et intervenants du gym;
* les permissions associées aux différents rôles;
* l'authentification JWT pour les opérations sensibles;
* un environnement reproductible avec Docker Compose;
* une base de données séparée pour les tests.

---

## Compatibilité OpenActive

L'API sera compatible avec OpenActive lorsque les ressources concernées peuvent être représentées selon ce standard.

---

# Personas

## Membre

Le membre est un utilisateur inscrit à GymFly.

Il peut notamment :

* consulter les succursales;
* consulter les cours;
* consulter son abonnement;
* réserver une place dans un cours;
* annuler une réservation;
* consulter ses réservations;
* inviter un membre de sa famille ou un invité lorsque le service le permet.

Un abonnement actif peut être nécessaire pour accéder à certains services.

---

## Invité / membre de famille

Un invité ou membre de famille est une personne accompagnant un membre de GymFly.

Il ne possède pas nécessairement son propre abonnement.

Le membre auquel l'invité est rattaché doit être présent dans la succursale lorsque l'invité utilise les installations.

Un invité peut notamment recevoir les services d'un entraîneur privé lorsque les conditions d'accès le permettent.

---

## Coach

Le coach anime les cours offerts par GymFly.

Il peut notamment :

* consulter les cours qui lui sont assignés;
* consulter l'horaire;
* consulter la salle du cours;
* consulter la liste des participants;
* gérer certaines informations concernant ses cours.

Un coach peut être associé à plusieurs cours.

Le coach correspond au rôle précédemment appelé « entraîneur » dans le modèle initial.

---

## Entraîneur privé

L'entraîneur privé offre un accompagnement individuel et personnalisé.

Il peut accompagner :

* un membre;
* un invité ou membre de famille accompagné par un membre.

Un entraîneur privé peut être un intervenant externe ou être également un employé du gym.

Une même personne peut donc, lorsque ses qualifications le permettent, être à la fois :

* coach;
* kinésiologue;
* entraîneur privé.

---

## Kinésiologue

Le kinésiologue fournit les services professionnels liés à la kinésiologie offerts par GymFly.

Selon les services disponibles, il peut notamment :

* effectuer des évaluations;
* analyser la condition physique d'un membre;
* établir des recommandations;
* préparer ou recommander des programmes d'entraînement;
* effectuer des suivis;
* accompagner les membres dans l'atteinte de leurs objectifs.

---

## Commis d'entretien

Le commis d'entretien assure principalement la propreté et l'entretien quotidien des installations.

Son rôle est comparable à celui d'un concierge.

Il veille notamment à la propreté :

* des salles;
* des vestiaires;
* des toilettes;
* des espaces communs;
* des autres installations de la succursale.

Lorsqu'il remarque un problème nécessitant une réparation spécialisée, il peut le signaler afin qu'une intervention soit créée.

---

## Préposé au service à la clientèle

Le préposé au service à la clientèle accompagne les membres et les visiteurs dans leurs interactions avec GymFly.

Il peut notamment :

* consulter les informations d'un membre;
* modifier les informations autorisées d'un membre;
* consulter les cours;
* aider un membre avec une réservation;
* modifier ou annuler une réservation lorsque cela est permis;
* fournir de l'information concernant les services du gym.

---

## Associé aux ventes et adhésions

L'associé aux ventes et adhésions s'occupe principalement de l'inscription et des abonnements.

Il peut notamment :

* créer un membre;
* accompagner une personne lors de son adhésion;
* créer un abonnement;
* renouveler un abonnement;
* modifier un abonnement;
* consulter l'état d'un abonnement;
* informer les membres sur les différentes options d'adhésion.

---

## Technicien(ne) en équipements de gym

Le technicien en équipements de gym est responsable de l'entretien technique et de la réparation des appareils d'entraînement.

Il peut notamment :

* consulter les équipements;
* consulter leur état;
* effectuer un diagnostic;
* placer un équipement en maintenance;
* signaler un équipement hors service;
* documenter une réparation;
* consulter l'historique des interventions sur un équipement;
* remettre un équipement en service.

Ce rôle concerne les équipements d'entraînement et non les infrastructures générales du bâtiment.

---

## Assistant-gérant

L'assistant-gérant participe à la gestion quotidienne d'une succursale.

Il peut effectuer la majorité des opérations courantes nécessaires au fonctionnement du gym.

Certaines décisions restent cependant sous la responsabilité du gérant, particulièrement lorsqu'elles impliquent :

* un engagement légal;
* une décision importante concernant la succursale;
* la définition des normes et politiques à faire respecter.

---

## Gérant

Le gérant est responsable d'une succursale.

Il supervise son fonctionnement et conserve le pouvoir décisionnel principal.

Il peut notamment :

* superviser les employés;
* gérer les ressources de la succursale;
* superviser les salles;
* superviser les équipements;
* approuver certaines interventions;
* prendre les décisions administratives importantes;
* déterminer les normes à faire respecter;
* prendre les décisions engageant légalement la succursale lorsqu'il possède l'autorité nécessaire.

---

## Personnel administratif

Le personnel administratif agit à un niveau plus global que le gérant d'une seule succursale.

Selon ses permissions, il peut effectuer des opérations concernant plusieurs succursales du réseau GymFly.

Il peut notamment participer à :

* la gestion administrative;
* la gestion des comptes et permissions;
* la supervision de plusieurs succursales;
* la production et la consultation d'informations administratives.

---

## Contractant

Le contractant est un travailleur externe sur appel.

Il se rend dans une succursale lorsqu'une réparation spécialisée est nécessaire sur le bâtiment ou ses infrastructures.

Il peut notamment intervenir sur :

* l'électricité;
* le câblage;
* la plomberie;
* la tuyauterie;
* la ventilation;
* la circulation de l'air;
* les installations du bâtiment;
* les portes et autres infrastructures;
* d'autres problèmes nécessitant un spécialiste externe.

Le contractant n'est pas responsable de la réparation normale des équipements d'entraînement.

Ses interventions peuvent être enregistrées dans GymFly afin de conserver l'historique des travaux effectués.

---

# Collections

## Succursales

Une succursale représente un centre d'entraînement du réseau GymFly.

Une succursale possède notamment :

* un identifiant;
* un nom;
* une adresse;
* un numéro de téléphone;
* un statut indiquant si elle est active.

Une succursale peut posséder plusieurs salles.

---

## Salles

Une salle représente un espace physique situé dans une succursale.

Les salles ne sont pas limitées aux endroits où sont donnés les cours.

Elles peuvent notamment représenter :

* une salle de musculation;
* une zone cardio;
* une salle de yoga;
* une salle de spinning;
* un vestiaire;
* une salle multifonctionnelle;
* tout autre espace du gym.

Une salle possède notamment :

* un identifiant;
* un nom;
* un type;
* une capacité;
* un statut;
* la succursale à laquelle elle appartient.

---

## Membres

Un membre possède notamment :

* un identifiant;
* un prénom;
* un nom;
* une adresse courriel unique;
* une date de naissance;
* un statut.

Il peut consulter ses abonnements et ses réservations.

---

## Abonnements

Un abonnement appartient à un membre.

Il possède notamment :

* un identifiant;
* un type;
* une date de début;
* une date de fin;
* un statut.

---

## Coachs

Un coach peut être associé à plusieurs cours.

Son profil contient notamment :

* un identifiant;
* un prénom;
* un nom;
* une adresse courriel;
* ses spécialités.

---

## Cours

Un cours est animé par un coach à une date et une heure déterminées.

Il possède notamment :

* un identifiant;
* un titre;
* une description;
* une heure de début;
* une heure de fin;
* une capacité maximale;
* un coach;
* une salle.

La capacité maximale limite le nombre de réservations.

---

## Réservations

Une réservation relie un membre à un cours.

Elle permet de suivre :

* l'inscription;
* la date de réservation;
* son statut;
* son annulation éventuelle.

---

## Équipements

Un équipement représente un appareil ou du matériel d'entraînement appartenant à une succursale.

Il possède notamment :

* un identifiant;
* un nom;
* un type;
* un numéro de série, lorsque disponible;
* un état;
* une salle;
* une date de mise en service.

Exemples d'états :

* `disponible`;
* `maintenance`;
* `hors_service`;
* `retire`.

---

## Maintenances d'équipements

Cette collection conserve l'historique d'entretien et de réparation des équipements.

Une entrée peut notamment contenir :

* l'équipement concerné;
* le technicien;
* la date;
* le type d'entretien;
* la description du problème;
* le travail effectué;
* le statut;
* des notes techniques.

L'historique doit être conservé même après la remise en service de l'équipement.

---

## Interventions

Une intervention représente un problème ou des travaux concernant principalement le bâtiment ou ses infrastructures.

Elle peut notamment concerner :

* la plomberie;
* l'électricité;
* le câblage;
* la ventilation;
* la tuyauterie;
* les installations physiques.

Une intervention possède notamment :

* un identifiant;
* une succursale;
* une salle ou une zone concernée, lorsque applicable;
* une description du problème;
* une catégorie;
* une priorité;
* un statut;
* une date de création;
* un contractant assigné;
* une date d'intervention;
* des notes sur les travaux réalisés.

---

# Modèle du domaine

```mermaid
erDiagram

    SUCCURSALE ||--o{ SALLE : possede
    SUCCURSALE ||--o{ INTERVENTION : necessite

    SALLE ||--o{ EQUIPEMENT : contient
    SALLE ||--o{ COURS : accueille

    MEMBRE ||--o{ ABONNEMENT : possede
    MEMBRE ||--o{ RESERVATION : effectue
    MEMBRE ||--o{ INVITE : accompagne

    COACH ||--o{ COURS : anime
    COURS ||--o{ RESERVATION : recoit

    EQUIPEMENT ||--o{ MAINTENANCE : possede
    TECHNICIEN ||--o{ MAINTENANCE : effectue

    CONTRACTANT ||--o{ INTERVENTION : effectue

    ENTRAINEUR_PRIVE }o--o{ MEMBRE : accompagne
    ENTRAINEUR_PRIVE }o--o{ INVITE : accompagne

    KINESIOLOGUE }o--o{ MEMBRE : suit
```

---

# Règles d'affaires

* une adresse courriel ne peut appartenir qu'à un seul membre;
* un membre doit posséder un abonnement valide lorsque le service réservé l'exige;
* un membre ne peut réserver le même cours qu'une seule fois;
* une réservation est refusée lorsque la capacité du cours est atteinte;
* la date de fin d'un abonnement doit être postérieure à sa date de début;
* l'heure de fin d'un cours doit être postérieure à son heure de début;
* un cours doit être associé à une salle pouvant accueillir l'activité;
* le nombre de réservations ne doit pas dépasser la capacité du cours;
* un invité ou membre de famille doit être accompagné par le membre auquel il est rattaché lorsqu'il utilise les installations;
* un entraîneur privé peut accompagner un membre ou son invité;
* une personne peut posséder plusieurs fonctions compatibles, par exemple coach, kinésiologue et entraîneur privé;
* un équipement hors service ne doit pas être présenté comme disponible;
* chaque maintenance d'un équipement doit être conservée dans son historique;
* les réparations techniques d'un équipement sont effectuées ou documentées par les personnes autorisées;
* les problèmes concernant le bâtiment peuvent entraîner la création d'une intervention;
* une intervention peut être assignée à un contractant;
* le contractant ne doit avoir accès qu'aux informations nécessaires à son intervention;
* l'assistant-gérant peut réaliser les opérations quotidiennes autorisées, mais certaines décisions restent réservées au gérant;
* le gérant conserve le pouvoir décisionnel de sa succursale pour les décisions qui lui sont attribuées;
* le personnel administratif peut disposer de permissions concernant plusieurs succursales;
* la suppression d'une ressource utilisée par une autre ressource doit être refusée ou remplacée par un changement de statut;
* seules les personnes autorisées peuvent créer, modifier ou supprimer les données administratives.

---

# Points d'accès proposés

Toutes les routes sont préfixées par `/api/v1`.

| Méthode  | Route                            | Description                                         |
| -------- | -------------------------------- | --------------------------------------------------- |
| `GET`    | `/succursales`                   | Lister les succursales                              |
| `POST`   | `/succursales`                   | Créer une succursale                                |
| `GET`    | `/succursales/{id}`              | Consulter une succursale                            |
| `PATCH`  | `/succursales/{id}`              | Modifier une succursale                             |
| `DELETE` | `/succursales/{id}`              | Désactiver ou supprimer une succursale              |
| `GET`    | `/salles`                        | Lister les salles                                   |
| `POST`   | `/salles`                        | Créer une salle                                     |
| `GET`    | `/salles/{id}`                   | Consulter une salle                                 |
| `PATCH`  | `/salles/{id}`                   | Modifier une salle                                  |
| `DELETE` | `/salles/{id}`                   | Désactiver ou supprimer une salle                   |
| `GET`    | `/membres`                       | Lister les membres                                  |
| `POST`   | `/membres`                       | Créer un membre                                     |
| `GET`    | `/membres/{id}`                  | Consulter un membre                                 |
| `PATCH`  | `/membres/{id}`                  | Modifier un membre                                  |
| `DELETE` | `/membres/{id}`                  | Désactiver un membre                                |
| `GET`    | `/abonnements`                   | Lister les abonnements                              |
| `POST`   | `/abonnements`                   | Créer un abonnement                                 |
| `GET`    | `/abonnements/{id}`              | Consulter un abonnement                             |
| `PATCH`  | `/abonnements/{id}`              | Modifier un abonnement                              |
| `DELETE` | `/abonnements/{id}`              | Annuler un abonnement                               |
| `GET`    | `/coachs`                        | Lister les coachs                                   |
| `POST`   | `/coachs`                        | Créer un coach                                      |
| `GET`    | `/coachs/{id}`                   | Consulter un coach                                  |
| `PATCH`  | `/coachs/{id}`                   | Modifier un coach                                   |
| `GET`    | `/cours`                         | Lister et filtrer les cours                         |
| `POST`   | `/cours`                         | Créer un cours                                      |
| `GET`    | `/cours/{id}`                    | Consulter un cours                                  |
| `PATCH`  | `/cours/{id}`                    | Modifier un cours                                   |
| `DELETE` | `/cours/{id}`                    | Annuler un cours                                    |
| `GET`    | `/reservations`                  | Lister les réservations autorisées                  |
| `POST`   | `/reservations`                  | Réserver une place                                  |
| `GET`    | `/reservations/{id}`             | Consulter une réservation                           |
| `DELETE` | `/reservations/{id}`             | Annuler une réservation                             |
| `GET`    | `/equipements`                   | Lister et filtrer les équipements                   |
| `POST`   | `/equipements`                   | Ajouter un équipement                               |
| `GET`    | `/equipements/{id}`              | Consulter un équipement                             |
| `PATCH`  | `/equipements/{id}`              | Modifier l'état ou les informations d'un équipement |
| `GET`    | `/equipements/{id}/maintenances` | Consulter l'historique d'un équipement              |
| `POST`   | `/equipements/{id}/maintenances` | Enregistrer une maintenance                         |
| `GET`    | `/interventions`                 | Lister les interventions                            |
| `POST`   | `/interventions`                 | Signaler ou créer une intervention                  |
| `GET`    | `/interventions/{id}`            | Consulter une intervention                          |
| `PATCH`  | `/interventions/{id}`            | Modifier ou assigner une intervention               |

Les collections retournant plusieurs ressources devront prendre en charge la pagination.

Les recherches pourront notamment être filtrées par succursale, salle, statut, date, membre, coach, type d'équipement et état.

---

# Autorisation proposée

L'API utilise JWT pour protéger les opérations sensibles.

| Persona                 | Permissions principales                                                          |
| ----------------------- | -------------------------------------------------------------------------------- |
| `membre`                | Consulter les services et gérer ses propres réservations                         |
| `invite`                | Accès limité lorsqu'il accompagne le membre auquel il est rattaché               |
| `coach`                 | Consulter ses cours et leurs participants                                        |
| `entraineur_prive`      | Consulter les informations nécessaires à ses accompagnements                     |
| `kinesiologue`          | Effectuer les évaluations et suivis autorisés                                    |
| `commis_entretien`      | Consulter les espaces et signaler des problèmes                                  |
| `service_clientele`     | Consulter/modifier les informations autorisées et aider avec les réservations    |
| `ventes_adhesions`      | Créer les membres et gérer les adhésions et abonnements                          |
| `technicien_equipement` | Gérer l'état, la maintenance et l'historique des équipements                     |
| `assistant_gerant`      | Gérer la majorité des opérations quotidiennes de sa succursale                   |
| `gerant`                | Gérer sa succursale et prendre les décisions relevant de son autorité            |
| `administratif`         | Effectuer des opérations administratives sur plusieurs succursales               |
| `contractant`           | Consulter et mettre à jour uniquement les interventions qui lui sont accessibles |

Une même personne peut posséder plusieurs rôles lorsque ses fonctions le nécessitent.

---

# Codes de réponse

| Code                        | Utilisation                       |
| --------------------------- | --------------------------------- |
| `200 OK`                    | Lecture ou modification réussie   |
| `201 Created`               | Ressource créée                   |
| `204 No Content`            | Suppression ou annulation réussie |
| `400 Bad Request`           | Données invalides                 |
| `401 Unauthorized`          | Jeton absent ou invalide          |
| `403 Forbidden`             | Permission insuffisante           |
| `404 Not Found`             | Ressource introuvable             |
| `409 Conflict`              | Conflit avec une règle d'affaires |
| `500 Internal Server Error` | Erreur inattendue du serveur      |

Exemple :

```json
{
  "erreur": {
    "code": "CAPACITE_ATTEINTE",
    "message": "Ce cours ne contient plus de place disponible."
  }
}
```

---

# Prérequis prévus

* Git;
* Docker;
* Docker Compose.

---

# Installation prévue

1. Cloner le projet :

```bash
git clone https://git.dti.crosemont.quebec/1772179/gymfly.git
cd gymfly
```

2. Créer un fichier `.env` à la racine du projet :

```dotenv
MARIADB_HOST=bd
MARIADB_ROOT_PASSWORD=<mot_de_passe_root>
MARIADB_DATABASE=gymfly
MARIADB_USER=<utilisateur>
MARIADB_PASSWORD=<mot_de_passe>
MARIADB_PORT=3306

DOMAINE=http://api_auth:8080/auth/
ADRESSE_CLE_PUBLIQUE=http://api_auth:8080/auth/.well-known/jwks.json
AUDIENCE=gymfly_api

API_PORT=8080
```

3. Créer un fichier `.env.test` utilisant une base distincte.

4. Construire et démarrer les conteneurs :

```bash
docker compose -p gymfly up --build
```

5. Pour repartir avec une base vide :

```bash
docker compose -p gymfly down -v
docker compose -p gymfly up --build
```

---

# Tests prévus

Les tests devront couvrir au minimum :

* les opérations CRUD des collections;
* la validation des données;
* l'authentification JWT;
* les rôles et permissions;
* les règles concernant les abonnements;
* les réservations en double;
* la capacité maximale des cours;
* l'association des cours aux salles;
* les invités et leur membre accompagnateur;
* l'état des équipements;
* l'historique des maintenances;
* la création et l'assignation des interventions;
* les restrictions d'accès des contractants;
* les ressources inexistantes;
* les conflits avec les règles d'affaires.

Commande cible :

```bash
docker compose -p gymfly --profile test up --build --abort-on-container-exit tests
```

---

# État du projet et développement futur

État actuel : **conception initiale**.

Prochaines étapes :

1. finaliser le modèle du domaine;
2. définir précisément les permissions de chaque persona;
3. créer la structure du projet et les fichiers Docker;
4. concevoir les migrations de la base de données;
5. implémenter l'authentification JWT et les rôles;
6. développer les collections;
7. développer les tests automatisés;
8. produire la spécification OpenAPI;
9. assurer la compatibilité OpenActive des ressources concernées;
10. préparer l'intégration continue dans GitLab.

---

# Contribution

Le travail doit être effectué dans une branche dédiée.

Toute fusion vers la branche principale devrait passer par une merge request et réussir les tests automatisés.

---

# Licence

Aucune licence n'a encore été choisie. Ajouter un fichier `LICENSE` avant toute diffusion publique du projet.
