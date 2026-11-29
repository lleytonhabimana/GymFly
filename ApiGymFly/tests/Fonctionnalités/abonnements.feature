
Feature: Consultation des abonnements

  Scenario: Consulter tous les abonnements
    When je demande la liste des abonnements
    Then la réponse retourne une liste

  Scenario: Consulter un abonnement existant
    When je demande un abonnement 1
    Then la réponse retourne le statut 200

  Scenario: Consulter un abonnement inexistant
    When je demande un abonnement 9999
    Then la réponse retourne le statut 404
  Scenario: Créer un nouvel abonnement
    When je crée un abonnement avec des informations valides
    Then la réponse retourne le statut 201
    And le nouvel abonnement apparaît dans la liste des abonnements

  Scenario: Supprimer un abonnement existant
    When je supprime l'abonnement 1
    Then la réponse retourne le statut 204
    And l'abonnement 1 n'existe plus

  Scenario: Supprimer un abonnement inexistant
    When je supprime l'abonnement 9999
    Then la réponse retourne le statut 404

  Scenario: Modifier un abonnement existant
    When je modifie l'abonnement 1 avec des informations valides
    Then la réponse retourne le statut 200
    And les informations de l'abonnement 1 sont modifiées

  Scenario: Modifier un abonnement inexistant
    When je modifie l'abonnement 9999 avec des informations valides
    Then la réponse retourne le statut 404