from datetime import date
from pydantic import BaseModel

class AbonnementRéponse(BaseModel):
   id:int
   type: str
   date_debut: date
   date_fin: date
   statut: str

