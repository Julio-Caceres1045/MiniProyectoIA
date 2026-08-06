import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
print(f"Clave detectada: {key[:5]}..." if key else "NO SE DETECTÓ NINGUNA CLAVE")

try:
    genai.configure(api_key=key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    res = model.generate_content("Hola, responde con la palabra FUNCIONA")
    print("Respuesta de Gemini:", res.text)
except Exception as e:
    print("Error al conectar con Gemini:", e)