
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.services.gemini_service import review_code
from backend.services.static_analysis import analyze_code


# Create the FastAPI application
app = FastAPI(
    title="AI Code Review Assistant",
    description="An AI-powered programming assistant",
    version="1.0.0"
)


# Allow local frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define the expected request data
class CodeRequest(BaseModel):
    language: str
    code: str = Field(min_length=1, max_length=20000)


# Homepage endpoint
@app.get("/")
def home():
    return {
        "message": "AI Code Review Assistant API is running!"
    }


# Code review endpoint
@app.post("/review")
def review(request: CodeRequest):

    language = request.language.strip().lower()

    # Validate programming language
    if language not in ["python", "cpp", "java"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported language. Choose Python, C++ or Java."
        )

    # Validate submitted code
    if not request.code.strip():
        raise HTTPException(
            status_code=400,
            detail="Please submit some code for review."
        )

    # Step 1: Perform language-specific static analysis
    try:
        static_result = analyze_code(request.code, language)

    except Exception:
        static_result = {
            "success": False,
            "tool": "Static Analyzer",
            "error": "Static analysis could not be completed."
        }

    # Step 2: Send submitted code to Gemini
    try:
        ai_result = review_code(request.code, language)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="The AI code review service is temporarily unavailable."
        )

    # Step 3: Return combined results
    return {
        "success": True,
        "language": language,
        "static_analysis": static_result,
        "ai_review": ai_result
    }
