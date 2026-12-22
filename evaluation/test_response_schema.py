import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.response_schema import InternAssistantResponse
from pydantic import ValidationError

print("TEST 1: Valid answer with citation")

try:
    InternAssistantResponse(
        status="answered",
        answer="The minimum internship duration is 12 weeks.",
        source_id="GLI_001",
        page=1,
        message="Based on the supplied document."
    )
    print("PASSED")
except ValidationError as e:
    print("FAILED:", e)

print("\nTEST 2: Invalid source ID")

try:
    InternAssistantResponse(
        status="answered",
        answer="Test answer",
        source_id="INVALID_ID",
        page=1,
        message="Test"
    )
    print("FAILED: Invalid source ID accepted.")
except ValidationError:
    print("PASSED: Invalid source ID rejected.")

print("\nTEST 3: Insufficient information")

try:
    InternAssistantResponse(
        status="insufficient_information",
        answer="Information not found in the provided documents.",
        source_id=None,
        page=None,
        message="Please contact the relevant university office."
    )
    print("PASSED")
except ValidationError as e:
    print("FAILED:", e)
