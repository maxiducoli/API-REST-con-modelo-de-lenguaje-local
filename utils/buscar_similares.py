import numpy as np
import faiss
import json
from sentence_transformers import SentenceTransformer

# Cargar índice FAISS
index = faiss.read_index(r"data\faiss_index.bin")

# Cargar respuestas desde JSON
with open(r"data\contextos.json", "r") as f:
    respuestas = json.load(f)

# Cargar contexto completo (pregunta + respuesta)
with open(r"data\contextos_completos.json", "r") as f:
    contextos_completos = json.load(f)

# Cargar modelo de embeddings
modelo_embedding = SentenceTransformer('all-MiniLM-L6-v2')

def buscar_contexto(pregunta_usuario, k=3):
    """
    Busca las 'k' preguntas más similares y devuelve sus respuestas.
    """
    # Codificar la nueva pregunta
    embedding_pregunta = modelo_embedding.encode([pregunta_usuario]).astype('float32')

    # Buscar en FAISS
    D, I = index.search(embedding_pregunta, k)

    # Obtener resultados más cercanos
    resultados = []
    for idx in I[0]:
        resultados.append(contextos_completos[idx])

    return resultados