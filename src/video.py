import gemini_client
import json

PROMPT_TEMPLATE = """
    Video context:
    "{user_context}"

    Task:
        - Generate content for a YouTube short.

    Requirements:
        - Create an engaging title
        - Create an SEO-optimized description
        - Create a continuous script (no timestamps, no annotations, no interruptions)
        - The tone should be viral and dynamic
        - use the same language as the video context.

    Output format (MANDATORY):
        - Return ONLY a valid JSON with this exact structure:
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


        
        
        



        
