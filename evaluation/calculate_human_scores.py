
import json
from pathlib import Path

# Define file paths
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "human_evaluation.json"
OUTPUT_FILE = BASE_DIR / "human_scores_results.json"

# Load human evaluation data
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    evaluation_data = json.load(file)

criteria = evaluation_data["criteria"]
evaluations = evaluation_data["evaluations"]

if not evaluations:
    raise ValueError("No human evaluation entries found.")

# Calculate average scores
criterion_totals = {criterion: 0 for criterion in criteria}
criterion_counts = {criterion: 0 for criterion in criteria}

for evaluation in evaluations:
    for criterion in criteria:
        if criterion not in evaluation:
            raise ValueError(
                f"Missing '{criterion}' score for test case {evaluation.get('id', 'Unknown')}"
            )

        score = evaluation[criterion]

        if not isinstance(score, int) or isinstance(score, bool) or not 1 <= score <= 5:
            raise ValueError(
                f"Invalid score for '{criterion}' in {evaluation.get('id')}. "
                "Scores must be integers from 1 to 5."
            )

        criterion_totals[criterion] += score
        criterion_counts[criterion] += 1

# Calculate averages
averages = {
    criterion: round(
        criterion_totals[criterion] / criterion_counts[criterion], 2
    )
    for criterion in criteria
}

overall_average = round(
    sum(averages.values()) / len(averages), 2
)

# Prepare results
results = {
    "total_evaluated_cases": len(evaluations),
    "criterion_averages": averages,
    "overall_average": overall_average,
    "maximum_score": 5
}

# Save results
with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)

# Display results
print("\n========== HUMAN EVALUATION RESULTS ==========\n")

print(f"Evaluated Test Cases: {len(evaluations)}")

for criterion, average in averages.items():
    print(f"{criterion.replace('_', ' ').title()}: {average}/5")

print("---------------------------------------------")
print(f"Overall Average: {overall_average}/5")
print("\nResults saved to:", OUTPUT_FILE)
