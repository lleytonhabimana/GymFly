
Feature: Consultation des membres

  Scenario: Consulter tous les membres
    When je demande la liste des membres
    Then la réponse retourne une liste 

  Scenario: Consulter un membre existant
    When je demande le membre 1
    Then la réponse retourne le statut 200

  Scenario: Consulter un membre inexistant
    When je demande le membre 9999
    Then la réponse retourne le statut 404

  Scenario: Créer un nouveau membre
    When je crée un membre avec des informations valides
    Then la réponse retourne le statut 201
    And le nouveau membre apparaît dans la liste des membres

  Scenario: Supprimer un membre existant
    When je supprime le membre 1
    Then la réponse retourne le statut 204
    And le membre 1 n'existe plus

  Scenario: Supprimer un membre inexistant
    When je supprime le membre 9999
    Then la réponse retourne le statut 404

  Scenario: Modifier un membre existant
    When je modifie le membre 1 avec des informations valides
    Then la réponse retourne le statut 200
    And les informations du membre 1 sont modifiées

  Scenario: Modifier un membre inexistant
    When je modifie le membre 9999 avec des informations valides
    Then la réponse retourne le statut 404