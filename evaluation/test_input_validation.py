import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pydantic import ValidationError
from src.input_validation import UserQuestion

tests = [
    ("Valid question", "What is the minimum internship duration?", True),
    ("Empty question", "", False),
    ("Spaces-only question", "     ", False),
    ("Question over 1000 characters", "A" * 1001, False),
]

passed = 0

for name, question, should_pass in tests:
    try:
        result = UserQuestion(question=question)

        if should_pass:
            print(f"PASSED: {name}")
            passed += 1
        else:
            print(f"FAILED: {name} should have been rejected.")

    except ValidationError:
        if not should_pass:
            print(f"PASSED: {name} correctly rejected.")
            passed += 1
        else:
            print(f"FAILED: {name} should have been accepted.")

print(f"\nRESULT: {passed}/{len(tests)} tests passed.")
