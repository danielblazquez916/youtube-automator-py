import os
import httpx
from dotenv import load_dotenv

model = "gemini-1.5-flash" # for easier modification

load_dotenv()

def request(prompt):
    api_key = os.getenv("GEMINI_KEY")

    if not api_key:
        raise ValueError("gemini key is missing")
    
    base_url = "https://generativelanguage.googleapis.com/v1beta/models"
    url = f"{base_url}/{model}:generateContent?key={api_key}"

    with httpx.Client() as client:
        response = client.post(url, json={
            "contents": [{
                "parts": [{"text": prompt}]
            }]
        })
        response.raise_for_status()
        
        # only the text
        return response.json()['candidates'][0]['content']['parts'][0]['text']