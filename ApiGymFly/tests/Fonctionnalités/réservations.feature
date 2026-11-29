
Feature: Consultation des réservations

  Scenario: Consulter toutes les réservations
    When je demande la liste des réservations
    Then la réponse retourne une liste 

  Scenario: Consulter une réservation existante
    When je demande la réservation 1
    Then la réponse retourne le statut 200

  Scenario: Consulter une réservation inexistante
    When je demande la réservation 9999
    Then la réponse retourne le statut 404
  Scenario: Créer une nouvelle réservation
    When je crée une réservation avec des informations valides
    Then la réponse retourne le statut 201
    And la nouvelle réservation apparaît dans la liste des réservations

  Scenario: Supprimer une réservation existante
    When je supprime la réservation 1
    Then la réponse retourne le statut 204
    And la réservation 1 n'existe plus

  Scenario: Supprimer une réservation inexistante
    When je supprime la réservation 9999
    Then la réponse retourne le statut 404

  Scenario: Modifier une réservation existante
    When je modifie la réservation 1 avec des informations valides
    Then la réponse retourne le statut 200
    And les informations de la réservation 1 sont modifiées

  Scenario: Modifier une réservation inexistante
    When je modifie la réservation 9999 avec des informations valides
    Then la réponse retourne le statut 404
    