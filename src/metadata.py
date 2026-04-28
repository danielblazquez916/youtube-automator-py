import os
from dotenv import load_dotenv
import httpx

load_dotenv()
api_key = os.getenv("GEMINI_KEY")

async def get_metadata(prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"

    headers = {
        "Content-Type": "application/json"
    }
    
    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ]
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, headers=headers, json=payload, timeout=60.0)

        if response.status_code == 200:
            data: str = response.json()["candidates"][0]["content"]["parts"][0]["text"]
            return data.replace("```json\n", "").replace("\n```", "")
        else:
            return f"Error {response.status_code}: {response.text}"



