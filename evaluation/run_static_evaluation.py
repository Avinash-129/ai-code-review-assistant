
import json
from pathlib import Path

from backend.services.static_analysis import analyze_code

# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_DIR = PROJECT_ROOT / "dataset"
OUTPUT_FILE = PROJECT_ROOT / "evaluation" / "static_results.json"

test_files = {
    "python_tests.json": "python",
    "cpp_tests.json": "cpp",
    "java_tests.json": "java"
}

all_results = []

print("Starting static analysis evaluation...\n")

for filename, language in test_files.items():
    file_path = DATASET_DIR / filename

    with file_path.open(encoding="utf-8") as file:
        test_cases = json.load(file)

    for test in test_cases:
        print(f"Testing {test['id']}: {test['description']}")

        try:
            result = analyze_code(test["code"], language)
        except Exception as error:
            result = {
                "success": False,
                "tool": "Unknown",
                "error": str(error)
            }

        record = {
            "id": test["id"],
            "language": language,
            "description": test["description"],
            "expected_issue": test["expected_issue"],
            "static_analysis": result
        }

        all_results.append(record)

        if result.get("success"):
            print(f"  Tool: {result.get('tool')}")
            print(f"  Issues found: {result.get('total_issues', 0)}")
        else:
            print(f"  Analysis failed: {result.get('error')}")

        print()

with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    json.dump(all_results, file, indent=4)

print("Static evaluation completed!")
print(f"Total test cases: {len(all_results)}")
print(f"Results saved to: {OUTPUT_FILE}")
