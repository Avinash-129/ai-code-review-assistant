
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.services.gemini_service import review_code
from backend.services.static_analysis import analyze_code


app = FastAPI(
    title="CodeLens - AI Code Review Assistant",
    description="An AI-powered programming assistant",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

# Serve CSS and JavaScript
app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)


class CodeRequest(BaseModel):
    language: str
    code: str = Field(min_length=1, max_length=20000)


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/review")
def review(request: CodeRequest):

    language = request.language.strip().lower()

    if language not in ["python", "cpp", "java"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported language. Choose Python, C++ or Java."
        )

    if not request.code.strip():
        raise HTTPException(
            status_code=400,
            detail="Please submit some code for review."
        )

    try:
        static_result = analyze_code(request.code, language)

    except Exception:
        static_result = {
            "success": False,
            "tool": "Static Analyzer",
            "error": "Static analysis could not be completed."
        }

    try:
        ai_result = review_code(request.code, language)

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="The AI code review service is temporarily unavailable."
        )

    return {
        "success": True,
        "language": language,
        "static_analysis": static_result,
        "ai_review": ai_result
    }
