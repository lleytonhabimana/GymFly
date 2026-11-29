from fastapi import APIRouter, HTTPException
from app.Interface.ModèlesRéponses.CoursRéponse import CoursRéponse
from app.Données.cours import cours

router = APIRouter(prefix="/cours", tags=["Cours"])

@router.get("", response_model=list[CoursRéponse])
def obtenir_cours():
    return cours


@router.get("/{id}", response_model=CoursRéponse)
def obtenir_cours_par_id(id: int):
    for un_cours in cours:
        if un_cours.id == id:
            return un_cours

    raise HTTPException(
        status_code=404,
        detail="Cours introuvable"
    )


@router.post("", response_model=CoursRéponse, status_code=201)
def creer_cours(nouveau_cours: dict):

    # Générer automatiquement le prochain ID
    nouvel_id = max((c.id for c in cours), default=0) + 1

    # Ajouter l'ID aux données reçues
    donnees = nouveau_cours.copy()
    donnees["id"] = nouvel_id

    # Valider les données avec le modèle existant
    cours_cree = CoursRéponse(**donnees)

    # Ajouter le cours à la liste
    cours.append(cours_cree)

    return cours_cree

@router.delete("/{id}", status_code=204)
def supprimer_cours(id: int):
    for un_cours in cours:
        if un_cours.id == id:
            cours.remove(un_cours)
            return

    raise HTTPException(
        status_code=404,
        detail="Cours introuvable"
    )

@router.put("/{id}", response_model=CoursRéponse)
def modifier_cours(id: int, cours_modifie: dict):

    for index, un_cours in enumerate(cours):
        if un_cours.id == id:

            donnees = cours_modifie.copy()
            donnees["id"] = id

            cours_mis_a_jour = CoursRéponse(**donnees)

            cours[index] = cours_mis_a_jour

            return cours_mis_a_jour

    raise HTTPException(
        status_code=404,
        detail="Cours introuvable"
    )