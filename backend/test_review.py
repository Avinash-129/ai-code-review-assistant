
from services.gemini_service import review_code

# Sample Python code containing an intentional bug
sample_code = """
def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)

numbers = []
print(calculate_average(numbers))
"""

# Ask Gemini to review the code
print("Sending code to Gemini for review...\n")

result = review_code(sample_code, "Python")

print("========== GEMINI CODE REVIEW ==========\n")
print(result)
