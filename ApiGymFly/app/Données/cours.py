
from app.Interface.ModèlesRéponses.CoursRéponse import CoursRéponse
from datetime import time

cours = [
    CoursRéponse(
        id=1,
        titre="Yoga",
        description="Cours de yoga pour débutants",
        heure_debut=time(9, 0),
        heure_fin=time(10, 0),
        capacite_maximale=20,
        coach="Sophie",
        salle="Salle A"
    ),
    CoursRéponse(
        id=2,
        titre="Cardio",
        description="Entraînement cardiovasculaire intensif",
        heure_debut=time(11, 0),
        heure_fin=time(12, 0),
        capacite_maximale=15,
        coach="Marc",
        salle="Salle B"
    ),
    CoursRéponse(
        id=3,
        titre="Musculation",
        description="Cours de renforcement musculaire",
        heure_debut=time(14, 0),
        heure_fin=time(15, 30),
        capacite_maximale=12,
        coach="Alex",
        salle="Salle C"
    )
]