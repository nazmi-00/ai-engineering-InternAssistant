import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.response_schema import InternAssistantResponse
from pydantic import ValidationError

print("TEST 1: Answer without citation")

try:
    InternAssistantResponse(
        status="answered",
        answer="Test answer",
        source_id=None,
        page=None,
        message="Test"
    )
    print("FAILED")
except ValidationError:
    print("PASSED: Missing citation rejected.")

print("\nTEST 2: Insufficient information with citation")

try:
    InternAssistantResponse(
        status="insufficient_information",
        answer="Not found",
        source_id="GLI_001",
        page=1,
        message="Contact office"
    )
    print("FAILED")
except ValidationError:
    print("PASSED: Citation rejected for insufficient information.")
