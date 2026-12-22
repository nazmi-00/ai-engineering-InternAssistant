import os
import json
import time
import sys
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.response_schema import InternAssistantResponse

load_dotenv(PROJECT_ROOT / ".env")

MODEL = "gemini-3.5-flash-lite"
DATASET_PATH = PROJECT_ROOT / "evaluation" / "week5_private_eval.json"

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

with open(DATASET_PATH, "r", encoding="utf-8-sig") as file:
    dataset = json.load(file)

item = dataset["items"][0]

prompt = f"""
You are InternAssistant.

Answer the question using ONLY the supplied context.

Rules:
1. Do not use outside knowledge or invent facts.
2. If the answer is supported, use status "answered".
3. For an answered response, include the supplied source ID and page.
4. If the answer is not supported, use status "insufficient_information".
5. For insufficient information, set source_id and page to null.
6. Do not make official university eligibility or approval decisions.
7. Keep the answer concise.
8. Do not invent citations.

Context:
Source ID: {item['source']}
Page: {item['page']}
{item['context']}

Question:
{item['question']}
"""

client = genai.Client(api_key=api_key)

config = types.GenerateContentConfig(
    temperature=0,
    response_mime_type="application/json",
    response_schema=InternAssistantResponse
)

print("Topic 6 Structured Output Test")
print("Model:", MODEL)
print("Test case:", item.get("id"))
print("Sending one request to Gemini...")

start_time = time.perf_counter()

try:
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=config
    )

    elapsed = time.perf_counter() - start_time

    result = response.parsed

    if result is None:
        raise ValueError("Gemini did not return a parsed structured response.")

    if not isinstance(result, InternAssistantResponse):
        result = InternAssistantResponse.model_validate(result)

    print("\nSTRUCTURED OUTPUT TEST: SUCCESS")
    print(result.model_dump_json(indent=2))
    print(f"Latency: {elapsed:.3f} seconds")

except Exception as error:
    elapsed = time.perf_counter() - start_time
    print("\nSTRUCTURED OUTPUT TEST: FAILED")
    print("Error:", error)
    print(f"Latency: {elapsed:.3f} seconds")
