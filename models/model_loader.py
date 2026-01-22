# models/model_loader.py

from llama_cpp import Llama
import os

def cargar_modelo():
    """
    Carga el modelo GGUF desde la carpeta especificada.
    Windows no me acepta model/solar-..... etc etc porque es una cagada.
    """
    #model_path = r"d:\Documentos\Mis Proyectos Python\Server_ChatBot\models\solar-mini\solar-10.7b-instruct-v1.0.Q4_K_S.gguf"
    model_path = r"d:\Documentos\Mis Proyectos Python\Server_ChatBot\models\microsodt\Phi-3-mini-4k-instruct-q4.gguf"
    #model_path = r"d:\Documentos\Mis Proyectos Python\Server_ChatBot\models\neural\neuralhermes-2.5-mistral-7b.Q4_K_M.gguf"
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"No se encontró el modelo en {model_path}")
    
    print("Cargando modelo...")
    modelo = Llama(model_path=model_path, n_ctx=2048)
    print("Modelo cargado.")
    
    return modelo