# 🤖 API de Chat Local con LLM

> *Una API REST ligera y privada para interactuar con un modelo de lenguaje local (LLM) mediante FastAPI. Ideal para integrar IA en tus aplicaciones sin depender de la nube.*

Este proyecto expone un **endpoint de chat inteligente** que:
- Usa un **modelo de lenguaje ejecutado localmente** (ej: Qwen2, Mistral, etc.)
- Soporta **historial de conversación**
- Se ejecuta 100% en tu máquina → **tus datos nunca salen de tu PC**

Perfecto para conectar con frontends, bots, asistentes técnicos o sistemas embebidos.

---

## 🚀 Características

✅ **API RESTful** con FastAPI  
✅ **Modelo LLM local** (cargado vía `models.model_loader`)  
✅ **Soporte de historial** por sesión o global  
✅ **Respuestas en tiempo real**  
✅ **Sin dependencia de APIs externas**  
✅ Listo para integrar con tu sistema RAG o usar como motor de chat autónomo

---

## 📂 Estructura del proyecto


tu-proyecto/
├── main.py ← API principal (FastAPI)
├── models/
│ ├── init.py
│ ├── model_loader.py ← Carga el modelo .gguf
│ └── inference_engine.py ← Genera respuestas con el LLM
└── requirements.txt ← Dependencias

Si usás llama-cpp-python u otra librería para el LLM, asegurate de instalarla también.

2. Implementar los módulos del modelo
Crea la carpeta models/ con:

model_loader.py: carga tu LLM (ej: LlamaCpp, Ollama, etc.)
inference_engine.py: define cómo se genera la respuesta a partir del modelo, mensaje e historial
3. Ejecutar el servidor
bash
1

El servidor corre en: http://127.0.0.1:8000

4. Hacer una consulta
Usá cualquier cliente HTTP (Postman, curl, frontend):

bash
Respuesta esperada:

json
También podés enviar historial:

json

🔒 Privacidad
Todo se ejecuta localmente.
No se requiere conexión a internet (una vez cargado el modelo).
Ideal para entornos sensibles o offline.
🧩 Integración sugerida
Frontend: React, Vue o HTML simple con fetch()
RAG: conectá este endpoint con tu base FAISS para respuestas basadas en documentos
Asistente técnico: usalo para responder preguntas sobre tu código o documentación
📝 Nota del autor
"Quiero que mi IA responda rápido, sin latencia de red… y sin compartir mis datos."
— Maximiliano Ducoli

📜 Licencia
Uso libre para fines personales, educativos o internos.
Si te sirve como base, ¡adelante! Solo citá la fuente.

🔌 Conectá tu IA local al mundo… sin salir de casa.
