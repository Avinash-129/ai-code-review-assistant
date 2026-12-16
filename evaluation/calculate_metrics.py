
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVALUATION_DIR = PROJECT_ROOT / "evaluation"

GROUND_TRUTH_FILE = EVALUATION_DIR / "ground_truth.json"
PREDICTIONS_FILE = EVALUATION_DIR / "predictions.json"
OUTPUT_FILE = EVALUATION_DIR / "metrics_results.json"


def load_json(file_path):
    """Load a JSON file."""
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def calculate_metrics(expected_data, predicted_data):
    """
    Calculate issue-level precision, recall and F1-score,
    plus exact-match accuracy across test cases.
    """

    true_positives = 0
    false_positives = 0
    false_negatives = 0
    exact_matches = 0

    total_cases = len(expected_data)

    for test in expected_data:
        test_id = test["id"]

        expected_issues = {
            issue["rule"]
            for issue in test["expected_issues"]
        }

        predicted_issues = set(predicted_data.get(test_id, []))

        # Compare expected and predicted issues
        true_positives += len(expected_issues & predicted_issues)
        false_positives += len(predicted_issues - expected_issues)
        false_negatives += len(expected_issues - predicted_issues)

        # Exact match: all expected and predicted issues must match
        if expected_issues == predicted_issues:
            exact_matches += 1

    # Calculate precision
    if true_positives + false_positives == 0:
        precision = 0.0
    else:
        precision = true_positives / (
            true_positives + false_positives
        )

    # Calculate recall
    if true_positives + false_negatives == 0:
        recall = 0.0
    else:
        recall = true_positives / (
            true_positives + false_negatives
        )

    # Calculate F1-score
    if precision + recall == 0:
        f1_score = 0.0
    else:
        f1_score = (
            2 * precision * recall
            / (precision + recall)
        )

    # Calculate exact-match accuracy
    accuracy = exact_matches / total_cases if total_cases else 0.0

    return {
        "total_test_cases": total_cases,
        "true_positives": true_positives,
        "false_positives": false_positives,
        "false_negatives": false_negatives,
        "exact_matches": exact_matches,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1_score, 4),
        "exact_match_accuracy": round(accuracy, 4)
    }


def main():
    ground_truth = load_json(GROUND_TRUTH_FILE)
    predictions = load_json(PREDICTIONS_FILE)

    # Combine static analysis predictions
    hybrid_predictions = {}

    for system in ["ruff", "cppcheck", "pmd", "gemini"]:
        for test_id, issues in predictions[system].items():
            hybrid_predictions.setdefault(test_id, set())
            hybrid_predictions[test_id].update(issues)

    # Convert sets to lists for processing
    hybrid_predictions = {
        test_id: list(issues)
        for test_id, issues in hybrid_predictions.items()
    }

    # Prepare systems for evaluation
    systems = {
        "Ruff": predictions["ruff"],
        "Cppcheck": predictions["cppcheck"],
        "PMD": predictions["pmd"],
        "Gemini": predictions["gemini"],
        "Hybrid System": hybrid_predictions
    }

    results = {}

    print("\n========== EVALUATION RESULTS ==========\n")

    for system_name, system_predictions in systems.items():
        # Evaluate only the test cases applicable to this system
        applicable_cases = [
            test for test in ground_truth
            if test["id"] in system_predictions
        ]

        metrics = calculate_metrics(
            applicable_cases,
            system_predictions
        )

        results[system_name] = metrics

        print(f"System: {system_name}")
        print(f"Precision: {metrics['precision']:.2%}")
        print(f"Recall: {metrics['recall']:.2%}")
        print(f"F1-score: {metrics['f1_score']:.2%}")
        print(
            f"Exact-match accuracy: "
            f"{metrics['exact_match_accuracy']:.2%}"
        )
        print(
            f"TP: {metrics['true_positives']} | "
            f"FP: {metrics['false_positives']} | "
            f"FN: {metrics['false_negatives']}"
        )
        print("-" * 45)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nEvaluation completed!")
    print(f"Results saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
