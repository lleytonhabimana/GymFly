import copy
import pytest

from app.Données.cours import cours
from app.Données.abonnements import abonnements
from app.Données.membres import membres
from app.Données.réservations import reservations
from pytest_bdd import when, then, parsers
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

CHEMINS = {
    "abonnements": "/abonnements",
    "abonnement": "/abonnements",
    "cours": "/cours",
    "membres": "/membres",
    "membre": "/membres",
    "réservations": "/reservations",
    "réservation": "/reservations",
}


# Sauvegarde des données initiales
COURS_INITIAUX = copy.deepcopy(cours)
ABONNEMENTS_INITIAUX = copy.deepcopy(abonnements)
MEMBRES_INITIAUX = copy.deepcopy(membres)
RESERVATIONS_INITIALES = copy.deepcopy(reservations)


@pytest.fixture(autouse=True)
def reinitialiser_donnees():

    # Restaurer les données avant chaque test
    cours[:] = copy.deepcopy(COURS_INITIAUX)
    abonnements[:] = copy.deepcopy(ABONNEMENTS_INITIAUX)
    membres[:] = copy.deepcopy(MEMBRES_INITIAUX)
    reservations[:] = copy.deepcopy(RESERVATIONS_INITIALES)

    yield

@when(
    parsers.parse("je demande la liste des {ressource}"),
    target_fixture="reponse"
)
def demander_liste(ressource):
    return client.get(CHEMINS[ressource])


@when(
    parsers.parse("je demande {article} {ressource} {id:d}"),
    target_fixture="reponse"
)
def demander_par_id(article, ressource, id):
    return client.get(f"{CHEMINS[ressource]}/{id}")


@then("la réponse retourne une liste")
def verifier_liste(reponse):
    assert reponse.status_code == 200
    assert isinstance(reponse.json(), list)
    assert len(reponse.json()) > 0


@then("la réponse retourne le statut 200")
def verifier_element(reponse):
    assert reponse.status_code == 200
    assert reponse.json()["id"] == 1


@then("la réponse retourne le statut 404")
def verifier_introuvable(reponse):
    assert reponse.status_code == 404

@when(
    "je crée un cours avec des informations valides",
    target_fixture="reponse"
)
def creer_cours():
    nouveau_cours = {
        "titre": "Pilates",
        "description": "Cours de Pilates pour débutants",
        "heure_debut": "10:00:00",
        "heure_fin": "11:00:00",
        "capacite_maximale": 15,
        "coach": "Julie",
        "salle": "Salle D"
    }

    return client.post("/cours", json=nouveau_cours)


@then("la réponse retourne le statut 201")
def verifier_creation(reponse):
    assert reponse.status_code == 201


@then("le nouveau cours apparaît dans la liste des cours")
def verifier_nouveau_cours(reponse):
    cours_cree = reponse.json()

    assert "id" in cours_cree

    resultat = client.get(f"/cours/{cours_cree['id']}")

    assert resultat.status_code == 200
    assert resultat.json()["titre"] == "Pilates"


# ======== TESTS DELETE ========

@when(
    parsers.parse("je supprime le cours {id:d}"),
    target_fixture="reponse"
)
def supprimer_cours(id):
    return client.delete(f"/cours/{id}")


@then("la réponse retourne le statut 204")
def verifier_suppression(reponse):
    assert reponse.status_code == 204


@then(
    parsers.parse("le cours {id:d} n'existe plus")
)
def verifier_cours_supprime(id):
    resultat = client.get(f"/cours/{id}")

    assert resultat.status_code == 404

# ======== TESTS PUT ========

@when(
    parsers.parse("je modifie le cours {id:d} avec des informations valides"),
    target_fixture="reponse"
)
def modifier_cours(id):
    cours_modifie = {
        "titre": "Yoga avancé",
        "description": "Cours de yoga pour niveau avancé",
        "heure_debut": "13:00:00",
        "heure_fin": "14:00:00",
        "capacite_maximale": 18,
        "coach": "Sophie",
        "salle": "Salle B"
    }

    return client.put(f"/cours/{id}", json=cours_modifie)


@then(
    parsers.parse("les informations du cours {id:d} sont modifiées")
)
def verifier_cours_modifie(id):
    resultat = client.get(f"/cours/{id}")

    assert resultat.status_code == 200
    assert resultat.json()["titre"] == "Yoga avancé"
    assert resultat.json()["capacite_maximale"] == 18


# ======== TESTS POST ========

@when("je crée un abonnement avec des informations valides", target_fixture="reponse")
def creer_abonnement():
    nouvel_abonnement = {
        "type": "Premium",
        "date_debut": "2026-11-01",
        "date_fin": "2027-11-01",
        "statut": "actif"
    }
    return client.post("/abonnements", json=nouvel_abonnement)


@then("le nouvel abonnement apparaît dans la liste des abonnements")
def verifier_nouvel_abonnement(reponse):
    abonnement_cree = reponse.json()
    assert "id" in abonnement_cree

    resultat = client.get(f"/abonnements/{abonnement_cree['id']}")
    assert resultat.status_code == 200
    assert resultat.json()["type"] == "Premium"


@when("je crée un membre avec des informations valides", target_fixture="reponse")
def creer_membre():
    nouveau_membre = {
        "prenom": "Alex",
        "nom": "Martin",
        "courriel": "alex.martin@example.com",
        "date_naissance": "2000-05-15",
        "statut": "actif"
    }
    return client.post("/membres", json=nouveau_membre)


@then("le nouveau membre apparaît dans la liste des membres")
def verifier_nouveau_membre(reponse):
    membre_cree = reponse.json()
    assert "id" in membre_cree

    resultat = client.get(f"/membres/{membre_cree['id']}")
    assert resultat.status_code == 200
    assert resultat.json()["prenom"] == "Alex"


@when("je crée une réservation avec des informations valides", target_fixture="reponse")
def creer_reservation():
    nouvelle_reservation = {
        "membre_id": 1,
        "cours_id": 1,
        "date_reservation": "2026-11-01T10:00:00",
        "statut": "confirmée",
        "date_annulation": None
    }
    return client.post("/reservations", json=nouvelle_reservation)


@then("la nouvelle réservation apparaît dans la liste des réservations")
def verifier_nouvelle_reservation(reponse):
    reservation_creee = reponse.json()
    assert "id" in reservation_creee

    resultat = client.get(f"/reservations/{reservation_creee['id']}")
    assert resultat.status_code == 200
    assert resultat.json()["membre_id"] == 1
    assert resultat.json()["cours_id"] == 1


# ======== TESTS DELETE ========

@when(parsers.parse("je supprime l'abonnement {id:d}"), target_fixture="reponse")
def supprimer_abonnement(id):
    return client.delete(f"/abonnements/{id}")


@then(parsers.parse("l'abonnement {id:d} n'existe plus"))
def verifier_abonnement_supprime(id):
    resultat = client.get(f"/abonnements/{id}")
    assert resultat.status_code == 404


@when(parsers.parse("je supprime le membre {id:d}"), target_fixture="reponse")
def supprimer_membre(id):
    return client.delete(f"/membres/{id}")


@then(parsers.parse("le membre {id:d} n'existe plus"))
def verifier_membre_supprime(id):
    resultat = client.get(f"/membres/{id}")
    assert resultat.status_code == 404


@when(parsers.parse("je supprime la réservation {id:d}"), target_fixture="reponse")
def supprimer_reservation(id):
    return client.delete(f"/reservations/{id}")


@then(parsers.parse("la réservation {id:d} n'existe plus"))
def verifier_reservation_supprime(id):
    resultat = client.get(f"/reservations/{id}")
    assert resultat.status_code == 404



# ======== TESTS PUT ========

@when(
    parsers.parse("je modifie l'abonnement {id:d} avec des informations valides"),
    target_fixture="reponse"
)
def modifier_abonnement(id):
    abonnement_modifie = {
        "type": "VIP",
        "date_debut": "2026-11-01",
        "date_fin": "2027-11-01",
        "statut": "actif"
    }
    return client.put(f"/abonnements/{id}", json=abonnement_modifie)


@then(parsers.parse("les informations de l'abonnement {id:d} sont modifiées"))
def verifier_abonnement_modifie(id):
    resultat = client.get(f"/abonnements/{id}")
    assert resultat.status_code == 200
    assert resultat.json()["type"] == "VIP"


@when(
    parsers.parse("je modifie le membre {id:d} avec des informations valides"),
    target_fixture="reponse"
)
def modifier_membre(id):
    membre_modifie = {
        "prenom": "Alexandre",
        "nom": "Martin",
        "courriel": "alexandre.martin@example.com",
        "date_naissance": "2000-05-15",
        "statut": "actif"
    }
    return client.put(f"/membres/{id}", json=membre_modifie)


@then(parsers.parse("les informations du membre {id:d} sont modifiées"))
def verifier_membre_modifie(id):
    resultat = client.get(f"/membres/{id}")
    assert resultat.status_code == 200
    assert resultat.json()["prenom"] == "Alexandre"


@when(
    parsers.parse("je modifie la réservation {id:d} avec des informations valides"),
    target_fixture="reponse"
)
def modifier_reservation(id):
    reservation_modifiee = {
        "membre_id": 1,
        "cours_id": 2,
        "date_reservation": "2026-11-01T10:00:00",
        "statut": "confirmée",
        "date_annulation": None
    }
    return client.put(f"/reservations/{id}", json=reservation_modifiee)


@then(parsers.parse("les informations de la réservation {id:d} sont modifiées"))
def verifier_reservation_modifiee(id):
    resultat = client.get(f"/reservations/{id}")
    assert resultat.status_code == 200
    assert resultat.json()["cours_id"] == 2
