from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import procesar_consulta_agente

app = FastAPI(title="FIFA Management API")

# Habilitar CORS total para desarrollo local
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConsultaRequest(BaseModel):
    pregunta: str

@app.get("/")
def home():
    return {"status": "API FIFA Funcional"}

@app.post("/api/agente")
def consultar_agente(req: ConsultaRequest):
    respuesta = procesar_consulta_agente(req.pregunta)
    return {"respuesta": respuesta}