from llama_cpp import Llama

# Ruta al modelo descargado
#model_path = r"d:\Documentos\Mis Proyectos Python\Server_ChatBot\models\solar-mini\solar-10.7b-instruct-v1.0.Q4_K_S.gguf"
model_path = "models\microsodt\Phi-3-mini-4k-instruct-q4.gguf"
#model_path = r"d:\Documentos\Mis Proyectos Python\Server_ChatBot\models\neural\neuralhermes-2.5-mistral-7b.Q4_K_M.gguf"
    
# Cargar el modelo
modelo = Llama(model_path=model_path)


# Prompt de entrada
prompt = "La capital de Francia es"

# Generar respuesta
respuesta = modelo(prompt)

# Mostrar resultado
print(respuesta)