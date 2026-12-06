from fastapi import FastAPI
from backend.medicos.routers.medico_router import router as router_medico
from backend.pacientes.routers.pacientes_routers import router as router_paciente
from backend.clinical.routers.clinical_routers import router as router_clinical
from backend.clinical_ai.routers.clinical_ai_routers import router as router_clinical_ai

app = FastAPI(title="MediaCare AI", 
description= "Sistema de Backend para MediaCare AI",
version="2.0.0")

app.include_router(router_medico)
app.include_router(router_paciente)
app.include_router(router_clinical)
app.include_router(router_clinical_ai)

@app.get("/")
def welcome():
    return {"message": ("Bienvenido a la primera versión de MediaCare AI")}
















