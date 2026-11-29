from pydantic import BaseModel
from datetime import datetime

class ReservationRéponse(BaseModel):
    id: int
    membre_id: int
    cours_id: int
    date_reservation: datetime
    statut: str
    date_annulation: datetime | None = None