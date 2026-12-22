import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

MODEL = "gemini-3.5-flash-lite"
DATASET_PATH = PROJECT_ROOT / "evaluation" / "week5_private_eval.json"

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

with open(DATASET_PATH, "r", encoding="utf-8-sig") as file:
    dataset = json.load(file)

item = dataset["items"][0]

system_instruction = """
You are InternAssistant, an assistant that answers
university internship questions using only the
provided context.

Rules:
1. Answer only using information in the context.
2. Do not use outside knowledge or invent facts.
3. If the answer is not available in the context,
   respond exactly:
   Information not found in the provided documents.
4. Keep the answer clear and concise.
5. For answerable questions, include the source ID.
6. Do not invent source IDs.
"""

prompt = f"""
{system_instruction}

Context:
Source ID: {item['source']}
Page: {item['page']}

{item['context']}

Question:
{item['question']}

Provide your answer now.
"""

client = genai.Client(api_key=api_key)

print("Topic 6 Gemini Smoke Test")
print(f"Model: {MODEL}")
print(f"Test case: {item.get('id', 'First sample')}")
print("Sending one request to Gemini...")

start_time = time.perf_counter()

try:
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0)
    )

    elapsed = time.perf_counter() - start_time

    print("\nSmoke test completed.")
    print(f"Response: {response.text or ''}")
    print(f"Latency: {elapsed:.3f} seconds")
    print("Status: SUCCESS")

except Exception as error:
    elapsed = time.perf_counter() - start_time
    print("\nSmoke test failed.")
    print(f"Error: {error}")
    print(f"Latency: {elapsed:.3f} seconds")
    print("Status: FAILED")
