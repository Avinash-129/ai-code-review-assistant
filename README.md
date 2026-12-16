
# AI Code Review and Programming Assistant

An AI-powered code review system that analyzes submitted source code, identifies potential programming issues, suggests corrections, and explains improvements.

The project combines traditional static analysis tools with Google's Gemini API to provide a hybrid code review experience for Python, C++, and Java.

## Features

- Supports Python, C++, and Java.
- Detects potential programming errors and code-quality issues.
- Uses static analysis tools for language-specific checks.
- Uses Google Gemini for AI-powered code reviews.
- Explains identified issues and suggests corrections.
- Provides a web-based interface for submitting code and viewing results.
- Uses FastAPI to connect the frontend with the analysis services.

## Supported Languages and Tools

| Programming Language | Static Analysis Tool |
|---|---|
| Python | Ruff |
| C++ | Cppcheck |
| Java | PMD |

**AI Model:** Google Gemini (`gemini-3.5-flash-lite`)

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| AI Integration | Google Gemini API |
| Static Analysis | Ruff, Cppcheck, PMD |
| Environment Management | Python Virtual Environment |
| Version Control | Git and GitHub |

## Project Architecture

The application follows a hybrid analysis approach.

1. The user selects a programming language and submits source code through the frontend.
2. The frontend sends the code to the FastAPI backend.
3. The backend identifies the appropriate static analysis tool.
4. The submitted code is analyzed using Ruff, Cppcheck, or PMD.
5. The same source code is sent to Gemini for AI-based review.
6. The backend combines the results into an API response.
7. The frontend displays the static analysis findings and Gemini's review.

## Project Structure

```text
ai-code-review-assistant/
│
├── backend/
│   ├── services/
│   │   ├── gemini_service.py
│   │   └── static_analysis.py
│   ├── main.py
│   └── __init__.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── dataset/
│   ├── python_tests.json
│   ├── cpp_tests.json
│   └── java_tests.json
│
├── evaluation/
│   ├── run_static_evaluation.py
│   ├── run_gemini_evaluation.py
│   ├── static_results.json
│   ├── gemini_results.json
│   ├── gemini_results_initial.json
│   └── evaluation_summary.md
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Prerequisites

Install the following before running the project:

- Python 3.10 or later.
- Git.
- Google Gemini API key.
- Ruff.
- Cppcheck.
- PMD.
- Java Development Kit (JDK), required for PMD.

Cppcheck and PMD must be installed and their executable paths configured in `backend/services/static_analysis.py` if they are not available through your system PATH.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Avinash-129/ai-code-review-assistant.git
cd ai-code-review-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the backend

From the project root directory, execute:

```bash
uvicorn backend.main:app --reload
```

The FastAPI backend will run at:

```text
http://127.0.0.1:8000
```

API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the frontend

Open the `frontend` folder in VS Code.

Use the Live Server extension to launch `index.html`.

The frontend communicates with the backend at:

```text
http://127.0.0.1:8000/review
```

Make sure the backend is running before submitting code.

## API Endpoint

### POST /review

Accepts source code and its programming language for analysis.

Example request:

```json
{
    "language": "python",
    "code": "def add(a, b):\n    return a + b"
}
```

Supported language values:

- `python`
- `cpp`
- `java`

The response contains:

- `success`: Request status.
- `language`: Submitted programming language.
- `static_analysis`: Findings from the relevant static analysis tool.
- `ai_review`: Gemini-generated code review.

## Evaluation

The project was evaluated using nine test cases.

| Language | Test Cases |
|---|---:|
| Python | 3 |
| C++ | 3 |
| Java | 3 |
| **Total** | **9** |

### Static Analysis Results

| Test Case | Tool | Issues Detected |
|---|---|---:|
| PY01 – Clean Python code | Ruff | 0 |
| PY02 – Unused variable | Ruff | 1 |
| PY03 – Division by zero | Ruff | 0 |
| CPP01 – Clean C++ code | Cppcheck | 0 |
| CPP02 – Uninitialized variable | Cppcheck | 2 |
| CPP03 – Integer division | Cppcheck | 0 |
| JAVA01 – Clean Java code | PMD | 0 |
| JAVA02 – Unconditional if statement | PMD | 1 |
| JAVA03 – Integer division | PMD | 0 |

**Total static analysis findings: 4.**

Gemini successfully generated reviews for all nine test cases and identified several logical and runtime issues that were not detected by the selected static analysis tools.

For detailed observations, see:

`evaluation/evaluation_summary.md`

## Running the Evaluation

Run static analysis evaluation:

```bash
python -m evaluation.run_static_evaluation
```

Run Gemini evaluation:

```bash
python -m evaluation.run_gemini_evaluation
```

The results are saved in the `evaluation` directory.

## Limitations

- The evaluation dataset currently contains only nine test cases.
- Static analysis tools cannot identify every logical or runtime error.
- Gemini may occasionally generate false positives or unnecessary suggestions.
- AI-generated reviews may vary between runs.
- Submitted code is analyzed but not executed.
- Suggested corrections should be reviewed and tested by a developer before use.

## Future Improvements

- Expand the evaluation dataset.
- Introduce precision, recall, and F1-score measurements.
- Improve AI review accuracy and output consistency.
- Add more programming languages.
- Introduce secure sandboxed code execution and automated testing.
- Improve result presentation with severity levels and clearer formatting.


## License

This project was developed for educational and academic purposes.
