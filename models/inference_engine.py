# models/inference_engine.py
# def generar_respuesta(modelo, mensaje_usuario, historial=None):
#     if historial is None:
#         historial = []
    
#     historial = limpiar_historial(historial)
#     # Prompt personalizado
#     prompt = f"""Eres un asistente técnico especializado en redes, sistemas y problemas comunes de usuarios.
# Tu tarea es responder preguntas técnicas de forma clara, precisa y profesional.
# Responde en lo posible con no más de 768 caracteres y nunca añadas preguntas extra ni simules una conversación.
# Solo responde a la pregunta que se te hace.

# Historial de la conversación:\n"""

#     for msg in historial:
#         prompt += msg + "\n"

#     prompt += f"Usuario: {mensaje_usuario}\nAsistente:"

#     # Generar respuesta con parámetros controlados
#     resultado = modelo(
#         prompt,
#         max_tokens=512,     # Más largo → más detalles
#         temperature=0.5,     # Más preciso
#         stop=["\nUsuario:"], # Evita bucles
#         echo=False
#     )

#     return resultado["choices"][0]["text"].strip()
# def generar_respuesta(modelo, mensaje_usuario, historial=None):
#     if historial is None:
#         historial = []

#     # Formato oficial de Phi-3-mini
#     messages = []

#     # Añadir rol de sistema
#     messages.append({
#         "role": "system",
#         "content": "Eres un asistente técnico especializado en redes, sistemas y soporte IT. Responde siempre de forma clara, paso a paso y profesional."
#     })

#     # Añadir historial si existe
#     for i in range(0, len(historial), 2):
#         if i < len(historial):
#             messages.append({"role": "user", "content": historial[i].replace("Usuario: ", "").strip()})
#         if i + 1 < len(historial):
#             messages.append({"role": "assistant", "content": historial[i+1].replace("Asistente: ", "").strip()})

#     # Añadir nuevo mensaje del usuario
#     messages.append({"role": "user", "content": mensaje_usuario})

#     # Aplicar la plantilla oficial de Phi-3-mini
#     prompt = ""
#     for msg in messages:
#         role = msg["role"]
#         content = msg["content"]
#         prompt += f"<|{role}|>\n{content}\n"

#     # Indicar que el asistente debe responder
#     prompt += "<|assistant|>\n"

#     # Generar respuesta
#     resultado = modelo(
#     prompt,
#         max_tokens=300,
#         temperature=0.5,
#         top_p=0.9,
#         stop=["\n###"],     # Detener cuando termine el turno
#         echo=False
#     )

#     return resultado["choices"][0]["text"].strip()
# def limpiar_historial(historial, max_turnos=5):
#     """
#     Mantiene solo los últimos turnos para evitar sobrecargar el contexto.
#     """
#     return historial[-max_turnos:]


from typing import List, Dict
import json
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

def limpiar_historial(historial: List[str], max_turnos: int = 5) -> List[str]:
    """
    Limpia el historial manteniendo solo los últimos turnos.
    """
    return historial[-max_turnos:]

def buscar_contexto(pregunta_usuario: str, k: int = 3) -> List[Dict[str, str]]:
    """
    Busca las 'k' preguntas más similares a la entrada del usuario.
    """
    index = faiss.read_index(r"data\faiss_index.bin")
    with open(r"data\contextos_completos.json", "r") as f:
        contextos_completos = json.load(f)

    modelo_embedding = SentenceTransformer('all-MiniLM-L6-v2')
    embedding_pregunta = modelo_embedding.encode([pregunta_usuario]).astype('float32')

    D, I = index.search(embedding_pregunta, k)
    resultados = [contextos_completos[i] for i in I[0]]
    
    return resultados

def generar_respuesta(modelo, mensaje_usuario: str, historial: List[str] = None):
    """
    Genera una respuesta desde el modelo local, incluyendo contexto adicional.
    """
    if historial is None:
        historial = []

    historial = limpiar_historial(historial)
    contextos_similares = buscar_contexto(mensaje_usuario)

    # Armar el prompt con contexto y rol definido
    prompt = """Eres un asistente técnico especializado en redes y sistemas informáticos.
Responde paso a paso y con claridad.
Si hay información técnica disponible, úsala. Si no, responde con lo que sepas tú.

Contexto relevante:"""

    for ctx in contextos_similares:
        prompt += f"\n{ctx['pregunta']}\n→ {ctx['respuesta']}"

    prompt += "\n\nHistorial de la conversación:"
    for msg in historial:
        prompt += "\n" + msg

    prompt += f"\nUsuario: {mensaje_usuario}\nAsistente:"

    # Generar respuesta desde el modelo local
    resultado = modelo(
        prompt,
        max_tokens=512,
        temperature=0.5,
        top_p=0.9,
        stop=["\n###", "\nUsuario:"],
        echo=False
    )

    return resultado["choices"][0]["text"].strip()