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

item = next(x for x in dataset["items"] if x["id"] == "Q08")

prompt = f"""
You are InternAssistant.

Answer using ONLY the supplied context.

Rules:
1. Never invent facts, amounts, dates or requirements.
2. If the answer is not supported by the context,
   set status to "insufficient_information".
3. For insufficient information, set source_id and page to null.
4. State clearly that the information is not found
   in the provided documents.
5. Recommend contacting the relevant university office.
6. Do not use outside knowledge.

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

print("Topic 6 Abstention Guardrail Test")
print("Model:", MODEL)
print("Test case:", item["id"])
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
        raise ValueError("Gemini did not return a parsed response.")

    if not isinstance(result, InternAssistantResponse):
        result = InternAssistantResponse.model_validate(result)

    print("\nABSTENTION TEST: SUCCESS")
    print(result.model_dump_json(indent=2))

    if result.status == "insufficient_information":
        print("GUARDRAIL: PASSED - Correctly abstained.")
    else:
        print("GUARDRAIL: FAILED - Expected abstention.")

    print(f"Latency: {elapsed:.3f} seconds")

except Exception as error:
    elapsed = time.perf_counter() - start_time
    print("\nABSTENTION TEST: ERROR")
    print("Error:", error)
    print(f"Latency: {elapsed:.3f} seconds")
