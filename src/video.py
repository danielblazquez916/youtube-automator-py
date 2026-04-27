import gemini_client
import json

PROMPT_TEMPLATE = """
    Contexto del video:
    "{user_context}"

    Tarea:
        - Genera contenido para un short de YouTube.

    Requisitos:
        - Crea un título atractivo
        - Crea una descripción optimizada para SEO
        - Crea un guion continuo (sin marcas de tiempo, sin anotaciones, sin interrupciones)
        - El tono debe ser viral y dinámico

    Formato de salida (OBLIGATORIO):
        - Devuelve SOLO un JSON válido con esta estructura exacta:
        {
            "title": "string",
            "description": "string",
            "script": "string"
        }
"""

class video:
    def __init__(self, context, video_type):
        self.video_type = video_type # I won't use it for now
        self.prompt = PROMPT_TEMPLATE.format(user_context=context)

    def start_proccesing(self):
        pass

    def get_metadata(self):
        result = gemini_client.request(self.prompt)
        data: dict = json.loads(result)

        self.title = data.get("title")
        self.description = data.get("description")
        self.script = data.get("script")


        
        
        



        
