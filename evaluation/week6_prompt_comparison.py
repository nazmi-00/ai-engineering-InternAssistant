import os
import json
import time
import csv
from pathlib import Path
from datetime import datetime, timezone

from dotenv import load_dotenv
from google import genai
from google.genai import types

ROOT = Path(__file__).resolve().parent.parent

load_dotenv(ROOT / ".env")

MODEL = "gemini-3.5-flash-lite"
DATASET_PATH = ROOT / "evaluation" / "week5_private_eval.json"
CONFIG_PATH = ROOT / "config" / "integration_configs_v1.json"
OUTPUT_PATH = ROOT / "evaluation" / "week6_prompt_context_comparison.csv"

ABSTENTION = "Information not found in the provided documents."

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

with open(DATASET_PATH, "r", encoding="utf-8-sig") as f:
    dataset = json.load(f)

with open(CONFIG_PATH, "r", encoding="utf-8-sig") as f:
    config_data = json.load(f)

items = dataset["items"]
configurations = config_data["configurations"]

if len(items) != 10:
    raise ValueError(f"Expected 10 evaluation cases, found {len(items)}")

if len(configurations) != 3:
    raise ValueError("Expected exactly 3 configurations: V1, V2 and V3")

client = genai.Client(api_key=api_key)

results = []

for config in configurations:
    config_id = config["id"]
    config_name = config["name"]
    system_prompt = config["prompt"]

    print(f"\nStarting {config_id}: {config_name}")

    for index, item in enumerate(items, start=1):
        prompt = f"""
{system_prompt}

Document context:
Source ID: {item['source']}
Page: {item['page']}

{item['context']}

User question:
{item['question']}

Answer now using the required rules.
"""

        print(f"{config_id} - Question {index}/10 ({item['id']})")

        start = time.perf_counter()
        response_text = ""
        error_message = ""
        usage_metadata = None

        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(temperature=0)
            )
            response_text = response.text or ""

            if response.usage_metadata:
                usage_metadata = {
                    "prompt_token_count": response.usage_metadata.prompt_token_count,
                    "candidates_token_count": response.usage_metadata.candidates_token_count,
                    "total_token_count": response.usage_metadata.total_token_count
                }

        except Exception as error:
            error_message = str(error)

        latency = round(time.perf_counter() - start, 3)

        results.append({
            "configuration_id": config_id,
            "configuration_name": config_name,
            "case_id": item["id"],
            "response": response_text,
            "latency_seconds": latency,
            "usage_metadata": json.dumps(usage_metadata) if usage_metadata else "",
            "error": error_message,
            "run_timestamp_utc": datetime.now(timezone.utc).isoformat()
        })

        print(f"Latency: {latency}s")

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

fieldnames = [
    "configuration_id",
    "configuration_name",
    "case_id",
    "response",
    "latency_seconds",
    "usage_metadata",
    "error",
    "run_timestamp_utc"
]

with open(OUTPUT_PATH, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print("\nComparison run completed.")
print(f"Total executions: {len(results)}")
print(f"Results saved to: {OUTPUT_PATH}")
print("Ground-truth answers were not sent to the model.")
