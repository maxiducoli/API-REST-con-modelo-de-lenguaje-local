import pandas as pd
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
import json


# Ruta al archivo CSV con preguntas y respuestas
#datos = pd.read_csv(r"data\datos_tecnicos.csv")

try:
    datos = pd.read_csv(r"data\datos_tecnicos.csv", encoding="utf-8-sig")
except UnicodeDecodeError:
    print("Error de codificación. Probando con latin1...")
    datos = pd.read_csv(r"data\datos_tecnicos.csv", encoding="latin1")

# Extraer solo las preguntas para convertir a vectores
preguntas = datos["pregunta"].tolist()
respuestas = datos["respuesta"].tolist()

# Cargar un modelo ligero para generar embeddings
modelo_embedding = SentenceTransformer('all-MiniLM-L6-v2')

# Codificar todas las preguntas en vectores
embeddings = modelo_embedding.encode(preguntas)

# Convertir a formato compatible con FAISS
embeddings_np = np.array(embeddings).astype('float32')

dimension = embeddings_np.shape[1]  # Tamaño del vector
index = faiss.IndexFlatL2(dimension)  # Índice simple de búsqueda por distancia

# Añadir los embeddings al índice
index.add(embeddings_np)

# Guardar el índice localmente
faiss.write_index(index, r"data\faiss_index.bin")

# Guardar las respuestas en un archivo JSON
with open(r"data\contextos.json", "w") as f:
    json.dump(respuestas, f)

contextos = [{"pregunta": p, "respuesta": r} for p, r in zip(preguntas, respuestas)]

with open("data/contextos_completos.json", "w") as f:
    json.dump(contextos, f)

