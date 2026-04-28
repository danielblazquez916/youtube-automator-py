from fastapi import FastAPI
import asyncio
from src import metadata
import json

prompt_template = """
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
        {{
            "title": "string",
            "description": "string",
            "script": "string"
        }}
"""

app = FastAPI()

@app.post("/")
async def get_context(payload: dict):
    prompt = prompt_template.format(user_context=payload.get("context"))
    data = await metadata.get_metadata(prompt)

    return json.loads(data)

