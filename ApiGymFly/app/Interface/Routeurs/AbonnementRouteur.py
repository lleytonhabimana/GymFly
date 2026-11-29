from fastapi import APIRouter, HTTPException
from app.Interface.ModèlesRéponses.AbonnementRéponse import AbonnementRéponse
from app.Données.abonnements import abonnements

router = APIRouter(prefix="/abonnements", tags=["Abonnements"])

@router.get("", response_model=list[AbonnementRéponse])
def obtenir_abonnements():
    return abonnements


@router.get("/{id}", response_model=AbonnementRéponse)
def obtenir_abonnement(id: int):
    for abonnement in abonnements:
        if abonnement.id == id:
            return abonnement

    raise HTTPException(
        status_code=404,
        detail="Abonnement introuvable"
    )


# ======== POST ========

@router.post("", response_model=AbonnementRéponse, status_code=201)
def creer_abonnement(nouvel_abonnement: dict):
    nouvel_id = max((a.id for a in abonnements), default=0) + 1

    donnees = nouvel_abonnement.copy()
    donnees["id"] = nouvel_id

    abonnement_cree = AbonnementRéponse(**donnees)
    abonnements.append(abonnement_cree)

    return abonnement_cree


# ======== DELETE ========

@router.delete("/{id}", status_code=204)
def supprimer_abonnement(id: int):
    for abonnement in abonnements:
        if abonnement.id == id:
            abonnements.remove(abonnement)
            return

    raise HTTPException(
        status_code=404,
        detail="Abonnement introuvable"
    )


# ======== PUT ========

@router.put("/{id}", response_model=AbonnementRéponse)
def modifier_abonnement(id: int, abonnement_modifie: dict):
    for index, abonnement in enumerate(abonnements):
        if abonnement.id == id:
            donnees = abonnement_modifie.copy()
            donnees["id"] = id

            abonnement_mis_a_jour = AbonnementRéponse(**donnees)
            abonnements[index] = abonnement_mis_a_jour

            return abonnement_mis_a_jour

    raise HTTPException(
        status_code=404,
        detail="Abonnement introuvable"
    )
