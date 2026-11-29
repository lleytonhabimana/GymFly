from fastapi import APIRouter, HTTPException
from app.Interface.ModèlesRéponses.MembresRéponse import MembreRéponse
from app.Données.membres import membres

router = APIRouter(prefix="/membres", tags=["Membres"])

@router.get("", response_model=list[MembreRéponse])
def obtenir_membres():
    return membres


@router.get("/{id}", response_model=MembreRéponse)
def obtenir_membre(id: int):
    for membre in membres:
        if membre.id == id:
            return membre

    raise HTTPException(
        status_code=404,
        detail="Membre introuvable"
    )


# ======== POST ========

@router.post("", response_model=MembreRéponse, status_code=201)
def creer_membre(nouveau_membre: dict):
    nouvel_id = max((m.id for m in membres), default=0) + 1

    donnees = nouveau_membre.copy()
    donnees["id"] = nouvel_id

    membre_cree = MembreRéponse(**donnees)
    membres.append(membre_cree)

    return membre_cree


# ======== DELETE ========

@router.delete("/{id}", status_code=204)
def supprimer_membre(id: int):
    for membre in membres:
        if membre.id == id:
            membres.remove(membre)
            return

    raise HTTPException(
        status_code=404,
        detail="Membre introuvable"
    )


# ======== PUT ========

@router.put("/{id}", response_model=MembreRéponse)
def modifier_membre(id: int, membre_modifie: dict):
    for index, membre in enumerate(membres):
        if membre.id == id:
            donnees = membre_modifie.copy()
            donnees["id"] = id

            membre_mis_a_jour = MembreRéponse(**donnees)
            membres[index] = membre_mis_a_jour

            return membre_mis_a_jour

    raise HTTPException(
        status_code=404,
        detail="Membre introuvable"
    )
