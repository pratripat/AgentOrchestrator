import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from core.agent_action import AgentAction

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise RuntimeError("Add Gemini API Key to .env file")

client = genai.Client()
MODEL = "gemini-3.1-flash-lite"
# MODEL = "gemini-3.5-flash-lite"
OUTPUT_FOLDER = "output"

# interaction types
USR_REQ = "usr_req"
ENQUIRY = "enquiry"
FINAL_RESPONSE = "final_response"
TOOL_CALL = "tool_call"
TOOL_RESPONSE = "tool_response"
INTERACTION_TYPES = {ENQUIRY, FINAL_RESPONSE, TOOL_CALL}

def get_response(prompt, model=MODEL):
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=AgentAction
        )
    )
    return response.text