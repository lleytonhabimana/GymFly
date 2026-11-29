from app.Interface.ModèlesRéponses.RéservationRéponse import ReservationRéponse
from datetime import datetime

reservations = [
    ReservationRéponse(
        id=1,
        membre_id=1,
        cours_id=1,
        date_reservation=datetime(2026, 10, 20, 9, 30),
        statut="confirmée",
        date_annulation=None
    ),
    ReservationRéponse(
        id=2,
        membre_id=2,
        cours_id=2,
        date_reservation=datetime(2026, 10, 21, 14, 0),
        statut="confirmée",
        date_annulation=None
    ),
    ReservationRéponse(
        id=3,
        membre_id=3,
        cours_id=1,
        date_reservation=datetime(2026, 10, 22, 10, 15),
        statut="annulée",
        date_annulation=datetime(2026, 10, 23, 8, 0)
    )
]