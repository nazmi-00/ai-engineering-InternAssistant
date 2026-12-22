import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
import json
from pathlib import Path

from src.ai_service import answer_question

project_root = Path(__file__).resolve().parent.parent
dataset_path = project_root / "evaluation" / "week5_private_eval.json"

with open(dataset_path, "r", encoding="utf-8-sig") as file:
    dataset = json.load(file)

item = next(case for case in dataset["items"] if case["id"] == "Q08")

result = answer_question(
    question=item["question"],
    context=item["context"],
    source_id=item["source"],
    page=item["page"]
)

print("\nABSTENTION INTEGRATION TEST")
print("===========================")
print(result.model_dump_json(indent=2))

if result.status == "insufficient_information":
    print("\nPASSED: The service correctly abstained.")
else:
    print("\nFAILED: The service should have abstained.")
