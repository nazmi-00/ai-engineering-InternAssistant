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

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

with open(DATASET_PATH, "r", encoding="utf-8-sig") as f:
    dataset = json.load(f)

with open(CONFIG_PATH, "r", encoding="utf-8-sig") as f:
    config_data = json.load(f)

with open(OUTPUT_PATH, "r", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    results = list(reader)

items = {item["id"]: item for item in dataset["items"]}
configurations = {config["id"]: config for config in config_data["configurations"]}

failed_rows = [
    row for row in results
    if row["error"] or not row["response"].strip()
]

print(f"Existing records: {len(results)}")
print(f"Records to retry: {len(failed_rows)}")
print("Successful records will be preserved.")

if not failed_rows:
    print("No failed records found. Nothing to retry.")
    raise SystemExit(0)

client = genai.Client(api_key=api_key)

for index, row in enumerate(failed_rows, start=1):
    config = configurations[row["configuration_id"]]
    item = items[row["case_id"]]

    prompt = f"""
{config['prompt']}

Document context:
Source ID: {item['source']}
Page: {item['page']}

{item['context']}

User question:
{item['question']}

Answer now using the required rules.
"""

    print(
        f"\nRetry {index}/{len(failed_rows)}: "
        f"{row['configuration_id']} - {row['case_id']}"
    )

    # Stay below the free-tier requests-per-minute limit.
    time.sleep(6)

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

    row["response"] = response_text
    row["latency_seconds"] = str(latency)
    row["usage_metadata"] = (
        json.dumps(usage_metadata) if usage_metadata else ""
    )
    row["error"] = error_message
    row["run_timestamp_utc"] = datetime.now(timezone.utc).isoformat()

    # Save after every attempt to protect completed work.
    with open(OUTPUT_PATH, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Latency: {latency}s")
    print("Status:", "SUCCESS" if response_text and not error_message else "FAILED")

remaining = [
    row for row in results
    if row["error"] or not row["response"].strip()
]

print("\nRetry process completed.")
print(f"Total records: {len(results)}")
print(f"Remaining failed records: {len(remaining)}")
print(f"Updated CSV: {OUTPUT_PATH}")
