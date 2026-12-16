
import json
import time
from pathlib import Path

from backend.services.gemini_service import review_code

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_DIR = PROJECT_ROOT / "dataset"
OUTPUT_FILE = PROJECT_ROOT / "evaluation" / "gemini_results.json"

test_files = [
    "python_tests.json",
    "cpp_tests.json",
    "java_tests.json"
]

all_results = []

print("Starting Gemini evaluation...\n")

for filename in test_files:
    file_path = DATASET_DIR / filename

    with file_path.open(encoding="utf-8") as file:
        test_cases = json.load(file)

    language = filename.split("_")[0].lower()

    for test in test_cases:
        print(f"Testing {test['id']}: {test['description']}")

        try:
            result = review_code(test["code"], language)
            success = True
        except Exception as error:
            result = str(error)
            success = False

        record = {
            "id": test["id"],
            "language": language,
            "description": test["description"],
            "expected_issue": test["expected_issue"],
            "success": success,
            "gemini_review": result
        }

        all_results.append(record)

        print("  Gemini review:", "Completed" if success else "Failed")
        if not success:
            print("  Error:", result)

        print()
        time.sleep(2)

with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    json.dump(all_results, file, indent=4, ensure_ascii=False)

print("Gemini evaluation completed!")
print(f"Total test cases: {len(all_results)}")
print(f"Results saved to: {OUTPUT_FILE}")
