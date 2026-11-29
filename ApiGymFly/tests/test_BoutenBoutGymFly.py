
from pytest_bdd import scenarios, when, then, parsers
from fastapi.testclient import TestClient
from pathlib import Path
from app.main import app


client = TestClient(app)

# ======== SCENARIOS ========

DOSSIER_FEATURES = Path(__file__).resolve().parent / "Fonctionnalités"

scenarios(str(DOSSIER_FEATURES / "abonnements.feature"))
scenarios(str(DOSSIER_FEATURES / "cours.feature"))
scenarios(str(DOSSIER_FEATURES / "membres.feature"))
scenarios(str(DOSSIER_FEATURES / "réservations.feature"))

# ======== TESTS DES LISTES ========

@when(
    parsers.parse("je demande la liste des {ressource}"),
    target_fixture="reponse"
)
def demander_liste(ressource):
    chemins = {
        "abonnements": "/abonnements",
        "cours": "/cours",
        "membres": "/membres",
        "réservations": "/reservations"
    }

    return client.get(chemins[ressource])


@then("la réponse retourne une liste")
def verifier_liste(reponse):
    assert reponse.status_code == 200
    assert isinstance(reponse.json(), list)
    assert len(reponse.json()) > 0


# ======== TESTS PAR IDENTIFIANT ========

@when(
    parsers.parse("je demande {article} {ressource} {id:d}"),
    target_fixture="reponse"
)
def demander_par_id(article, ressource, id):
    chemins = {
        "abonnement": "/abonnements",
        "cours": "/cours",
        "membre": "/membres",
        "réservation": "/reservations"
    }

    return client.get(f"{chemins[ressource]}/{id}")


# ======== VERIFICATION 200 ========

@then("la réponse retourne le statut 200")
def verifier_element(reponse):
    assert reponse.status_code == 200
    assert reponse.json()["id"] == 1


# ======== VERIFICATION 404 ========

@then("la réponse retourne le statut 404")
def verifier_introuvable(reponse):
    assert reponse.status_code == 404
