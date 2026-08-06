import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configurar API Key de Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Herramientas del Agente
def consultar_estadio(nombre_estadio: str):
    """Obtiene información de disponibilidad de un estadio."""
    return f"El estadio {nombre_estadio} está operativo y con capacidad completa."

def consultar_estadisticas_jugador(nombre_jugador: str):
    """Consulta los goles y minutos jugados de un jugador."""
    return f"Jugador {nombre_jugador}: 2 goles anotados, 180 minutos jugados."

# Definición del modelo
tools = [consultar_estadio, consultar_estadisticas_jugador]
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    tools=tools
)

chat_session = model.start_chat(enable_automatic_function_calling=True)

def procesar_consulta_agente(mensaje: str) -> str:
    prompt_contexto = (
        "Eres el asistente virtual oficial del torneo FIFA. "
        "Responde de forma breve y precisa sobre estadios, programación y estadísticas.\n\n"
        f"Consulta: {mensaje}"
    )
    response = chat_session.send_message(prompt_contexto)
    return response.text