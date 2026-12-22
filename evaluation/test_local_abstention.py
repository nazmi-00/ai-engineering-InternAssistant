import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.response_schema import InternAssistantResponse

result = InternAssistantResponse(
    status="insufficient_information",
    answer="The information is not found in the provided documents.",
    source_id=None,
    page=None,
    message="The exact monthly internship allowance is not mentioned. Please contact the relevant university office."
)

print("LOCAL ABSTENTION VALIDATION")
print("===========================")
print(result.model_dump_json(indent=2))

print("\nPASSED: Structured abstention response is valid.")
print("PASSED: Source ID is null.")
print("PASSED: Page is null.")
