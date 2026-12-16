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
