import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError

from tenacity import (
    retry,
    retry_if_exception,
    stop_after_attempt,
    wait_random_exponential
)

from core.agent_action import AgentAction

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise RuntimeError("Add Gemini API Key to .env file")

client = genai.Client()
# MODEL = "gemini-3.1-flash-lite"
MODEL = "gemini-3.5-flash-lite"
# MODEL = "gemini-4-hydrogen"
OUTPUT_FOLDER = "output/workspace"

# interaction types
USR_REQ = "usr_req"
ENQUIRY = "enquiry"
FINAL_RESPONSE = "final_response"
AGENT_CALL = "agent_call"
TOOL_CALL = "tool_call"
TOOL_RESPONSE = "tool_response"
AGENT_INTERACTION_TYPES = {ENQUIRY, FINAL_RESPONSE, TOOL_CALL, AGENT_CALL}


def is_retryable_error(exception):
    return (
        isinstance(exception, ServerError)
        and exception.response.status_code in [500, 502, 503, 504]
    )

@retry(
    retry=retry_if_exception(is_retryable_error),
    wait=wait_random_exponential(
        multiplier=1,
        max=30
    ),
    stop=stop_after_attempt(4),
    reraise=True
)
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