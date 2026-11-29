from app.Interface.ModèlesRéponses.MembresRéponse import MembreRéponse
from datetime import date

membres = [
    MembreRéponse(
        id=1,
        prenom="Sophie",
        nom="Tremblay",
        courriel="sophie.tremblay@example.com",
        date_naissance=date(1998, 5, 15),
        statut="actif"
    ),
    MembreRéponse(
        id=2,
        prenom="Marc",
        nom="Gagnon",
        courriel="marc.gagnon@example.com",
        date_naissance=date(1995, 8, 22),
        statut="actif"
    ),
    MembreRéponse(
        id=3,
        prenom="Alex",
        nom="Dubois",
        courriel="alex.dubois@example.com",
        date_naissance=date(2001, 3, 10),
        statut="inactif"
    )
]