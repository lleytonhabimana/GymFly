
Feature: Consultation des cours

  Scenario: Consulter tous les cours
    When je demande la liste des cours
    Then la réponse retourne une liste 

  Scenario: Consulter un cours existant
    When je demande le cours 1
    Then la réponse retourne le statut 200

  Scenario: Consulter un cours inexistant
    When je demande le cours 9999
    Then la réponse retourne le statut 404
  
Scenario: Créer un nouveau cours
    When je crée un cours avec des informations valides
    Then la réponse retourne le statut 201
    And le nouveau cours apparaît dans la liste des cours


Scenario: Supprimer un cours existant
    When je supprime le cours 1
    Then la réponse retourne le statut 204
    And le cours 1 n'existe plus

Scenario: Supprimer un cours inexistant
    When je supprime le cours 9999
    Then la réponse retourne le statut 404

Scenario: Modifier un cours existant
    When je modifie le cours 1 avec des informations valides
    Then la réponse retourne le statut 200
    And les informations du cours 1 sont modifiées

Scenario: Modifier un cours inexistant
    When je modifie le cours 9999 avec des informations valides
    Then la réponse retourne le statut 404