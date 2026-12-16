
from services.static_analysis import analyze_python_code

sample_code = """
import os

def calculate_total(price, quantity):
    unused_variable = 100
    return price * quantity
"""

print("Running Ruff static analysis...\n")

result = analyze_python_code(sample_code)

print("========== STATIC ANALYSIS RESULTS ==========")

print("Success:", result["success"])
print("Total issues:", result.get("total_issues", 0))

for issue in result.get("issues", []):
    print("\nIssue:", issue["message"])
    print("Rule:", issue["code"])
    print("Location:", issue["location"])
