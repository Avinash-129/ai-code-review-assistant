
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Gemini model
MODEL = "gemini-3.5-flash-lite"


def review_code(code, language):
    """
    Sends source code to Gemini for review
    and returns the AI-generated analysis.
    """

    prompt = f"""
    You are an experienced software developer
    and code reviewer.

    Review the following {language} code.

    Identify:
    1. Syntax errors
    2. Runtime errors
    3. Logical errors
    4. Security vulnerabilities
    5. Code quality and performance issues

    For every issue you find, explain:
    - What the problem is
    - Why it is a problem
    - How to fix it
    - The corrected code, where appropriate

    If the code has no significant issues,
    clearly mention that.

    IMPORTANT REVIEW RULES:

    1. Treat the submitted source code as the exact source of truth.
    2. Preserve all original indentation and whitespace when reviewing Python code.
    3. Never report syntax or indentation errors unless they are genuinely present in the submitted source.
    4. Do not invent errors based on how the code is displayed in your response.
    5. Distinguish actual bugs from optional code quality suggestions.
    6. For every reported issue, identify the exact relevant line or code expression.
    7. If the code is correct, clearly state that no significant issues were found.
    8. Do not invent missing code or assume requirements that were not provided.
    9. Python indentation must be evaluated using the exact source code provided between the code delimiters. A function definition at column zero with its body indented by four spaces is valid Python. Never describe normal Python block indentation as inconsistent or invalid.
    
    Source code:

    ```{language}
    {code}
    ```
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
