from datetime import date
from app.Interface.ModèlesRéponses.AbonnementRéponse import AbonnementRéponse

abonnements = [
    AbonnementRéponse(
        id=1,
        type="Mensuel",
        date_debut=date(2026, 10, 1),
        date_fin=date(2026, 10, 31),
        statut="actif"
    ),
    AbonnementRéponse(
        id=2,
        type="Annuel",
        date_debut=date(2026, 1, 1),
        date_fin=date(2026, 12, 31),
        statut="actif"
    ),
    AbonnementRéponse(
        id=3,
        type="Trimestriel",
        date_debut=date(2026, 5, 1),
        date_fin=date(2026, 8, 1),
        statut="expiré"
    )
]