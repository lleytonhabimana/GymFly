from fastapi import FastAPI

from app.Interface.Routeurs.AbonnementRouteur import router as abonnement_router
from app.Interface.Routeurs.CoursRouteur import router as cours_router
from app.Interface.Routeurs.MembresRouteur import router as membres_router
from app.Interface.Routeurs.RéservationRouteur import router as reservation_router


app = FastAPI(
    title="GymFly API",
    description="API REST pour un réseau de gyms urbains",
    version="1.0.0"
)

# Inclusion des routeurs
app.include_router(abonnement_router)
app.include_router(cours_router)
app.include_router(membres_router)
app.include_router(reservation_router)


@app.get("/")
async def root():
    return {"message": "Bienvenue sur GymFly API"}


@app.get("/test")
def test():
    return {"message": "Docker fonctionne !"}