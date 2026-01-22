from fastapi import FastAPI, Body
from pydantic import BaseModel
import uvicorn
from models.model_loader import cargar_modelo
from models.inference_engine import generar_respuesta
# main.py

# Cargar el modelo al iniciar
modelo = cargar_modelo()

# Historial temporal (en memoria)
historial_global = []

# Crear la aplicación FastAPI
app = FastAPI()

# Definir estructura de entrada
class ChatRequest(BaseModel):
    mensaje: str
    historial: list[str] = []

@app.post("/chat")
async def chat(request: ChatRequest):
    global historial_global
    
    # Usar el historial recibido o el almacenado
    if request.historial:
        historial_actual = request.historial
    else:
        historial_actual = historial_global

   
    # Generar respuesta
    respuesta = generar_respuesta(modelo, request.mensaje, historial_actual)

    # Guardar interacción en el historial
    historial_global.append(f"Usuario: {request.mensaje}")
    historial_global.append(f"Asistente: {respuesta}")

    return {"respuesta": respuesta}
# Ejecutar el servidor
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)