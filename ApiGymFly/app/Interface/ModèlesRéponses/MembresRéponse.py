from pydantic import BaseModel, EmailStr
from datetime import date

class MembreRéponse(BaseModel):
    id: int
    prenom: str
    nom: str
    courriel: EmailStr
    date_naissance: date
    statut: str