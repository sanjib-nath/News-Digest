import json
import os
from pathlib import Path

from dotenv import load_dotenv

from google import genai
from google.genai import types

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[1]
PROMPT_FILE = BASE_DIR / "data" / "prompt.md"
INPUT_FILE = BASE_DIR / "output" / "raw_news.json"

client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

def summarise():
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=INPUT_FILE.read_text(encoding="utf-8"),
        config=types.GenerateContentConfig(
            system_instruction=PROMPT_FILE.read_text(encoding="utf-8"),
            response_mime_type="application/json",
            max_output_tokens=65536,
            thinking_config=types.ThinkingConfig(thinking_level="HIGH"), #type: ignore
            tools=[
                types.Tool(url_context=types.UrlContext()),
            ],
        ),
    )

    if response.text is None:
        raise RuntimeError("The model returned no text output.")

    result = json.loads(response.text)
    if not isinstance(result, dict):
        raise ValueError("The model output must be a JSON object.")

    return result


