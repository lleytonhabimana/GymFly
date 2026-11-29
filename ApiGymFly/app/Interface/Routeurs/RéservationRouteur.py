from fastapi import APIRouter, HTTPException
from app.Interface.ModèlesRéponses.RéservationRéponse import ReservationRéponse
from app.Données.réservations import reservations

router = APIRouter(prefix="/reservations", tags=["Réservations"])

@router.get("", response_model=list[ReservationRéponse])
def obtenir_reservations():
    return reservations


@router.get("/{id}", response_model=ReservationRéponse)
def obtenir_reservation(id: int):
    for reservation in reservations:
        if reservation.id == id:
            return reservation

    raise HTTPException(
        status_code=404,
        detail="Réservation introuvable"
    )


# ======== POST ========

@router.post("", response_model=ReservationRéponse, status_code=201)
def creer_reservation(nouvelle_reservation: dict):
    nouvel_id = max((r.id for r in reservations), default=0) + 1

    donnees = nouvelle_reservation.copy()
    donnees["id"] = nouvel_id

    reservation_creee = ReservationRéponse(**donnees)
    reservations.append(reservation_creee)

    return reservation_creee


# ======== DELETE ========

@router.delete("/{id}", status_code=204)
def supprimer_reservation(id: int):
    for reservation in reservations:
        if reservation.id == id:
            reservations.remove(reservation)
            return

    raise HTTPException(
        status_code=404,
        detail="Réservation introuvable"
    )


# ======== PUT ========

@router.put("/{id}", response_model=ReservationRéponse)
def modifier_reservation(id: int, reservation_modifiee: dict):
    for index, reservation in enumerate(reservations):
        if reservation.id == id:
            donnees = reservation_modifiee.copy()
            donnees["id"] = id

            reservation_mise_a_jour = ReservationRéponse(**donnees)
            reservations[index] = reservation_mise_a_jour

            return reservation_mise_a_jour

    raise HTTPException(
        status_code=404,
        detail="Réservation introuvable"
    )
