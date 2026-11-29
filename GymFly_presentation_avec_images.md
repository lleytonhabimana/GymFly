---

marp: true
theme: default
paginate: true
--------------

# GymFly

## Analyse et contrat de l'API

API REST pour un réseau de gyms urbains

**Sprint 1**


![h:420](images/GymFly.png)

---

# Le problème

Un gym ne sert pas seulement à gérer des abonnements.

Chaque jour, plusieurs personnes doivent interagir avec le système :

* membres;
* coachs;
* employés;
* gestionnaires;
* techniciens;
* contractants.

**GymFly centralise ces opérations dans une même API.**



---

![bg :100% contain](images/GymFly_journee_images/02-une-Journée-gymfly.png)

---

# Situation 1 — Sophie veut s'entraîner

**Sophie Tremblay** est membre de GymFly Rosemont.

Elle ouvre l'application et veut trouver un cours de yoga disponible ce soir.

![bg right:50% contain](images/GymFly_16_images/persona-sophie.jpg)

### Besoin

> Trouver rapidement les cours correspondant à ses critères.

---

# Sophie recherche un cours

L'application peut interroger :

```http
GET /api/v1/cours?succursaleId=1&date=2026-09-22
```

L'API recherche les cours disponibles.

```text
Sophie
   ↓
Application membre
   ↓
GET /cours
   ↓
API GymFly
   ↓
Cours disponibles
```

---

# Sophie trouve son cours 

Elle choisit :

**Yoga débutant**

* 18 h 30
* GymFly Rosemont
* Salle Yoga
* Coach : Malik
* 3 places disponibles

Elle appuie sur **Réserver**.

![bg right:50% contain](images/GymFly_journee_images/05-sophie-reserve.png)

---


# Réserver une place

L'application envoie :

```http
POST /api/v1/reservations
```

```json
{
  "membreId": 25,
  "coursId": 42
}
```
Avant d'accepter, GymFly vérifie :

* abonnement valide ✓
* cours existant ✓
* place disponible ✓
* aucune réservation identique ✓
### `201 Created`

---

# Situation 2 — Malik donne le cours

**Malik Benali** est coach chez GymFly.

Il anime le cours de yoga réservé par Sophie.

![bg right:50% contain](images/GymFly_16_images/persona-coach.jpg)

Avant le cours, il peut consulter :

* son horaire;
* la salle;
* le nombre de participants;
* les informations nécessaires au cours.

---

# Coach → Cours

```text
Malik
  │
  │ anime
  ▼
┌───────────────────┐
│ Yoga débutant     │
│ 18 h 30           │
│ Salle Yoga        │
│ Capacité : 20     │
└───────────────────┘
          ▲
          │
     Réservations
          │
       Sophie
```

Un **Coach** peut animer plusieurs cours.

---

#  Situation 3 — Sophie vient avec Emma

Cette fois, Sophie veut venir au gym avec sa sœur **Emma**.

Emma n'est pas membre de GymFly.

Sophie l'ajoute comme invitée.

![bg right:50% contain ](images/GymFly_16_images/gym-friends.jpg)

---

# Règle des invités

```text
Sophie
Membre
   │
   │ accompagne
   ▼
Emma
Invitée
```

Emma peut accéder au gym **seulement lorsque Sophie est présente**.

Cette règle doit être appliquée par le système.

> Un invité n'est donc pas équivalent à un membre autonome.

---

# 🏋️ Situation 4 — Entraînement privé

Emma souhaite également recevoir de l'aide pour utiliser certains équipements.

Un **entraîneur privé** peut accompagner :

```text
Entraîneur privé
      │
      ├────────► Membre
      │
      └────────► Invité
```

L'entraîneur privé est différent du **Coach**, qui anime principalement les cours de groupe.

![bg right:50% contain ](images/GymFly_16_images/personal-trainer.jpg)

---

# 🔧 Situation 5 — Une machine tombe en panne

Pendant son entraînement, Sophie remarque qu'un tapis roulant ne fonctionne plus correctement.

Le problème est transmis au personnel.

![bg right:50% contain](images/GymFly_16_images/treadmill.jpg)

L'équipement passe de :

`disponible`

à :

`hors_service`

---

# Marc intervient

**Marc Gagnon** est technicien en équipements chez GymFly.

Sa responsabilité concerne les **machines d'entraînement**.

![bg right:50% contain](images/GymFly_16_images/persona-technician.jpg)

Il consulte l'équipement :

```http
GET /api/v1/equipements/14
```

---

# Historique de la machine

Marc constate que le tapis roulant a déjà eu plusieurs interventions.

```text
Tapis roulant #14
       │
       ├── 12 mars → Inspection
       │
       ├── 18 juin → Entretien
       │
       └── 22 sept. → Réparation
```

GymFly conserve donc un **historique de maintenance** pour chaque équipement.

---


<style scoped>
section {
  font-size: 25px;
}
</style>

# Marc effectue la réparation

Une fois le travail terminé :

```http
POST /api/v1/equipements/14/maintenances
```

La maintenance enregistre :

- le technicien;
- le problème;
- le travail effectué;
- la date;
- le statut.

Puis l'équipement peut redevenir :

### `disponible` ✓

![bg right:38% contain](images/GymFly_journee_images/08-marc-repare-equipement.png)

---

# Situation 6 — Sam remarque un autre problème

**Sam** est commis d'entretien.

Son travail principal est de garder les installations propres :

* vestiaires;
* salles;
* toilettes;
* espaces communs.

![bg right:38% contain](images/GymFly_journee_images/09-sam-entretien.png)

Mais il remarque de l'eau au sol près d'un mur.

---

# Ce n'est pas une machine

Le problème semble provenir d'un tuyau.

Sam ne doit pas effectuer elle-même une réparation spécialisée.

```text
Sam
  │
  │ signale
  ▼
Problème de plomberie
  │
  ▼
Intervention
```

Une **intervention bâtiment** est créée.

---

# Situation 7 — Carl reçoit l'intervention

**Carl Roy** est plombier contractant.

Il ne travaille pas quotidiennement pour GymFly.

Il est appelé lorsqu'une succursale nécessite une réparation spécialisée.

![bg right:38% contain](images/GymFly_16_images/persona-contractant.png)

---

# Intervention du contractant
Carl peut recevoir :

```text
GymFly Rosemont
────────────────────────
Type : Plomberie

Problème :
Fuite près des vestiaires

Priorité :
ÉLEVÉE

Statut :
ASSIGNÉE
```

Il n'a besoin que des informations nécessaires à son intervention.

---

# Séparation des responsabilités

Cette situation montre pourquoi GymFly distingue :

|               |                                 |
| ------------- | ------------------------------- |
| **Sam**  | Propreté et entretien quotidien |
| **Marc**   | Machines de gym                 |
| **Carl** | Bâtiment et infrastructures     |

Cela permet aussi de définir précisément leurs **permissions dans l'API**.

---

# Situation 8 — Maya aide un membre

**Maya** travaille au service à la clientèle.

Un membre se présente à l'accueil :

> « Je me suis inscrit au mauvais cours. »

![bg right:50% contain](images/GymFly_journee_images/11-maya-aide-membre.png)

Julie peut consulter la réservation et aider le membre à l'annuler ou à la modifier lorsque permis.

---

# Service à la clientèle

Julie peut avoir accès à :

```text
Membres
   │
   ├── Informations autorisées
   │
   └── Réservations
```

Mais son rôle ne lui donne pas automatiquement accès à toutes les opérations administratives.

C'est le principe de **contrôle d'accès par rôle**.

---

# Situation 9 — Thomas gère la succursale

**Thomas** est gérant de GymFly Rosemont.

Il supervise les opérations de sa succursale.

![bg right:38% contain](images/GymFly_16_images/persona-manager.jpg)

Il peut notamment superviser :

* les salles;
* les cours;
* les équipements;
* les employés;
* les interventions.

Il conserve également le pouvoir décisionnel de la succursale.

---

# Une journée chez GymFly

```text
08:00  Julie aide un membre
   │
10:15  Sam signale une fuite
   │
11:00  Carl reçoit l'intervention
   │
14:30  Marc répare un tapis roulant
   │
17:45  Sophie recherche un cours
   │
18:30  Malik donne le cours
   │
19:30  Sophie termine son entraînement
```

### Toutes ces opérations passent par la même API.

---

# Du besoin vers les ressources

Les situations précédentes font apparaître naturellement nos ressources.

```text
Sophie ───────► Membre
Emma ─────────► Invité
Malik ────────► Coach

Yoga ─────────► Cours
Inscription ──► Réservation

Tapis roulant ► Équipement
Réparation ───► Maintenance

Fuite ────────► Intervention
```

---

# Domaine GymFly

```text
Succursale
   │
   ├── Salles
   │     ├── Équipements
   │     │      └── Maintenances
   │     │
   │     └── Cours
   │            └── Réservations
   │
   └── Interventions

Membre
   ├── Abonnements
   ├── Invités
   └── Réservations

Coach ─────────► Cours
Contractant ───► Interventions
```

---

# Diagramme de contexte

![bg opacity:0.08](images/gym-background.jpg)

```text
        UTILISATEURS HUMAINS

 Membre    Coach    Employé    Gérant
    │        │         │         │
    ▼        ▼         ▼         ▼
┌─────────────────────────────────────┐
│         Applications clientes       │
└──────────────────┬──────────────────┘
                   │
                   ▼
            ┌─────────────┐
            │ API GymFly  │
            └─────────────┘
                   ▲
                   │
          Portail contractant
                   ▲
                   │
              Contractant
```

---

# Contrat OpenAPI

Les situations sont ensuite traduites en opérations API.

| Besoin                         | Opération                             |
| ------------------------------ | ------------------------------------- |
| Sophie cherche un cours        | `GET /cours`                          |
| Sophie réserve                 | `POST /reservations`                  |
| Marc consulte une machine      | `GET /equipements/{id}`               |
| Marc enregistre une réparation | `POST /equipements/{id}/maintenances` |
| Sam  signale un problème      | `POST /interventions`                 |
| Carl met à jour son travail   | `PATCH /interventions/{id}`           |

---

# Exemple — réservation de Sophie

```http
POST /api/v1/reservations
```

```json
{
  "membreId": 25,
  "coursId": 42
}
```

### Réponse

```http
201 Created
```

---

# Mais si le cours est complet ?

Sophie essaie de réserver...

```text
Capacité : 20
Réservations : 20
```

L'API refuse la réservation.

```http
409 Conflict
```

```json
{
  "title": "Capacité atteinte",
  "status": 409,
  "detail": "Le cours ne contient plus de place disponible."
}
```

---

# Sécurité

Chaque persona ne doit accéder qu'aux opérations nécessaires.

```text
                    JWT
                     │
                     ▼
Persona ───────► API GymFly
                     │
                     ▼
              Vérification
              des permissions
```

Exemple :

**Carl, contractant**

`GET /interventions` ✓

`PATCH /interventions/{id}` ✓

`DELETE /membres/{id}` ✗

---

# Documentation Swagger

Notre contrat OpenAPI peut être visualisé avec Swagger.

![bg right:42% contain](images/swagger-gymfly.png)

Swagger permet de :

* consulter les routes;
* voir les paramètres;
* examiner les schémas JSON;
* voir les codes de réponse;
* tester le contrat de l'API.

---

# Ce que le Sprint 1 nous donne

Grâce à l'analyse des situations réelles, nous avons identifié :

* 👥 les personas;
* 🏢 les ressources;
* 🔗 les relations;
* 📋 les règles d'affaires;
* 🔐 les permissions;
* 🌐 les routes REST;
* 📄 le contrat OpenAPI.

---

# GymFly

## Une API, plusieurs utilisateurs

```text
Membres
Coachs
Employés
Gestionnaires
Techniciens
Contractants
       │
       ▼
   API GymFly
```

**Sprint 1 — Analyse et contrat de l'API**
