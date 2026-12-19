import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise RuntimeError("Add Gemini API Key to .env file")

client = genai.Client()
MODEL = "gemini-3.1-flash-lite"
# MODEL = "gemini-3.5-flash-lite"
OUTPUT_FOLDER = "output"

def get_response(prompt, model=MODEL):
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    return response.text or ""