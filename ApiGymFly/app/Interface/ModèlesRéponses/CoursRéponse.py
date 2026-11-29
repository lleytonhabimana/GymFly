from pydantic import BaseModel
from datetime import time

class CoursRéponse(BaseModel):
    id: int
    titre: str
    description: str
    heure_debut: time
    heure_fin: time
    capacite_maximale: int
    coach: str
    salle: str