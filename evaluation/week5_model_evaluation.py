
import os
import json
import time
import requests
from pathlib import Path
from datetime import datetime, timezone
from dotenv import load_dotenv
from google import genai
from google.genai import types

# --------------------------------------------------
# 1. Project configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = PROJECT_ROOT / "evaluation" / "week5_private_eval.json"
RESULTS_DIR = PROJECT_ROOT / "evaluation" / "week5_results"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

load_dotenv(PROJECT_ROOT / ".env")

GEMINI_MODEL = "gemini-3.5-flash-lite"
OLLAMA_MODEL = "qwen2.5:1.5b"
OLLAMA_URL = "http://localhost:11434/api/chat"

# --------------------------------------------------
# 2. Load evaluation dataset
# --------------------------------------------------

with open(DATASET_PATH, "r", encoding="utf-8-sig") as file:
    dataset = json.load(file)

items = dataset["items"]

print(f"Loaded {len(items)} evaluation questions.")

# --------------------------------------------------
# 3. Connect to Gemini
# --------------------------------------------------

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

gemini_client = genai.Client(api_key=api_key)

# --------------------------------------------------
# 4. Common instructions for both models
# --------------------------------------------------

SYSTEM_INSTRUCTION = """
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
5. For answerable questions, include the source ID
   provided with the context.
6. Do not invent source IDs.
"""

def create_prompt(item):
    return f"""
{SYSTEM_INSTRUCTION}

Context:
Source ID: {item['source']}
Page: {item['page']}

{item['context']}

Question:
{item['question']}

Provide your answer now.
"""

# --------------------------------------------------
# 5. Run Gemini
# --------------------------------------------------

def run_gemini(item):
    prompt = create_prompt(item)
    start_time = time.perf_counter()

    try:
        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0
            )
        )

        elapsed = time.perf_counter() - start_time

        return {
            "response": response.text or "",
            "latency_seconds": round(elapsed, 3),
            "error": None
        }

    except Exception as error:
        elapsed = time.perf_counter() - start_time

        return {
            "response": "",
            "latency_seconds": round(elapsed, 3),
            "error": str(error)
        }

# --------------------------------------------------
# 6. Run local Qwen through Ollama API
# --------------------------------------------------

def run_qwen(item):
    prompt = create_prompt(item)
    start_time = time.perf_counter()

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "stream": False,
                "options": {
                    "temperature": 0
                }
            },
            timeout=180
        )

        response.raise_for_status()

        result = response.json()
        answer = result["message"]["content"]

        elapsed = time.perf_counter() - start_time

        return {
            "response": answer,
            "latency_seconds": round(elapsed, 3),
            "error": None
        }

    except Exception as error:
        elapsed = time.perf_counter() - start_time

        return {
            "response": "",
            "latency_seconds": round(elapsed, 3),
            "error": str(error)
        }

# --------------------------------------------------
# 7. Run both models on the same questions
# --------------------------------------------------

results = {
    "project": "InternAssistant",
    "evaluation_type": "Private mini model evaluation",
    "dataset": DATASET_PATH.name,
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "conditions": {
        "temperature": 0,
        "prompt": "Same prompt and context for both models",
        "gemini_model": GEMINI_MODEL,
        "ollama_model": OLLAMA_MODEL,
        "ollama_url": OLLAMA_URL
    },
    "results": []
}

for index, item in enumerate(items, start=1):

    print(
        f"\nQuestion {index}/{len(items)}: "
        f"{item['id']}"
    )

    print("Running Gemini...")
    gemini_result = run_gemini(item)

    print("Running Qwen...")
    qwen_result = run_qwen(item)

    results["results"].append({
        "question_id": item["id"],
        "answerable": item["answerable"],
        "expected_answer": item["expected_answer"],
        "source": item["source"],
        "page": item["page"],
        "gemini": gemini_result,
        "qwen": qwen_result
    })

    print(
        "Gemini latency:",
        gemini_result["latency_seconds"],
        "seconds"
    )

    print(
        "Qwen latency:",
        qwen_result["latency_seconds"],
        "seconds"
    )

# --------------------------------------------------
# 8. Save actual results
# --------------------------------------------------

output_path = (
    RESULTS_DIR / "week5_raw_model_results.json"
)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(
        results,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nEvaluation run completed.")
print(f"Results saved to: {output_path}")
print("Please inspect the saved results before scoring.")
