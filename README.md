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
- Combines static analysis findings with AI-generated reviews.
- Includes an evaluation framework using precision, recall, F1-score, and exact-match accuracy.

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
| Evaluation | Python, JSON |
| Version Control | Git and GitHub |

## Project Architecture

The application follows a hybrid analysis approach.

1. The user selects a programming language and submits source code through the frontend.
2. The frontend sends the code to the FastAPI backend.
3. The backend identifies the appropriate static analysis tool.
4. The submitted code is analyzed using Ruff, Cppcheck, or PMD.
5. The same source code is sent to Gemini for AI-based review.
6. The backend collects the static analysis findings and Gemini's review.
7. The frontend displays the results to the user.

### System Workflow

```text
             User
               |
               v
       Frontend Interface
        (HTML/CSS/JS)
               |
               v
         FastAPI Backend
               |
        +------+------+
        |             |
        v             v
 Static Analysis   Gemini API
        |             |
   +----+----+        |
   |    |    |        |
 Ruff Cppcheck PMD    |
   |    |    |        |
   +----+----+--------+
               |
               v
       Combined Results
               |
               v
       Frontend Display
```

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
│   ├── calculate_metrics.py
│   ├── calculate_human_scores.py
│   ├── ground_truth.json
│   ├── predictions.json
│   ├── static_results.json
│   ├── gemini_results.json
│   ├── gemini_results_initial.json
│   ├── metrics_results.json
│   ├── human_evaluation.json
│   ├── human_scores_results.json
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

The project was evaluated using nine test cases across three programming languages.

| Language | Test Cases |
|---|---:|
| Python | 3 |
| C++ | 3 |
| Java | 3 |
| **Total** | **9** |

The dataset contains three clean-code examples and six examples with predefined programming issues.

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

**Total raw static analysis findings: 4.**

Note: Cppcheck generated two findings related to the same underlying uninitialized-variable issue.

### Static Analysis Performance

| Tool | Precision | Recall | F1-score | Exact-match Accuracy |
|---|---:|---:|---:|---:|
| Ruff | 100% | 50% | 66.67% | 66.67% |
| Cppcheck | 100% | 50% | 66.67% | 66.67% |
| PMD | 100% | 50% | 66.67% | 66.67% |

Each static analysis tool was evaluated on three test cases corresponding to its programming language.

### Gemini AI Evaluation

Gemini successfully generated reviews for all nine test cases and identified all six predefined issues.

| Metric | Result |
|---|---:|
| Precision | 85.71% |
| Recall | 100% |
| F1-score | 92.31% |
| Exact-match Accuracy | 88.89% |

One false positive was observed: Gemini incorrectly reported an indentation inconsistency in the clean Python test case PY01.

### Hybrid System Evaluation

The hybrid system combines findings from Ruff, Cppcheck, PMD, and Gemini.

| Metric | Result |
|---|---:|
| Precision | 85.71% |
| Recall | 100% |
| F1-score | 92.31% |
| Exact-match Accuracy | 88.89% |

The hybrid system achieved the same measured results as Gemini alone on this dataset because Gemini already detected all six predefined issues. Therefore, this evaluation does not establish a measurable performance improvement from combining the tools.

### Rubric-Based Review Evaluation

The quality of the generated reviews was assessed using four criteria on a five-point scale.

| Criterion | Average Score |
|---|---:|
| Correctness | 4.44/5 |
| Explanation Quality | 4.33/5 |
| Suggestion Relevance | 4.00/5 |
| Corrected Code Quality | 4.22/5 |
| **Overall Average** | **4.25/5** |

These are provisional rubric-based ratings assigned during project evaluation. They were not collected through an independent human study.

### Evaluation Methodology

The evaluation metrics were calculated using ground-truth annotations and manually normalized predictions.

The following metrics were used:

- **Precision:** Proportion of detected issues that were correct.
- **Recall:** Proportion of predefined issues successfully detected.
- **F1-score:** Harmonic mean of precision and recall.
- **Exact-match accuracy:** Proportion of test cases where the predicted issue set exactly matched the expected issue set.

For detailed results, observations, and limitations, see:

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

Calculate evaluation metrics:

```bash
python -m evaluation.calculate_metrics
```

Calculate rubric-based review scores:

```bash
python -m evaluation.calculate_human_scores
```

The results are saved in the `evaluation` directory.

**Note:** Running Gemini evaluation makes API calls and may produce different results between runs. The metrics calculation uses the saved, manually normalized predictions rather than automatically extracting findings from raw Gemini responses.

## Limitations

- The evaluation dataset currently contains only nine test cases.
- Static analysis tools cannot identify every logical or runtime error.
- Gemini may occasionally generate false positives or unnecessary suggestions.
- AI-generated reviews may vary between runs.
- The evaluation predictions were manually annotated and normalized.
- The rubric-based scores are provisional and are not an independent human study.
- The system does not execute submitted source code.
- Suggested corrections should be reviewed and tested by a developer before use.

## Future Improvements

- Expand the evaluation dataset with more test cases and edge cases.
- Improve automated extraction and normalization of analyzer findings.
- Evaluate AI review consistency across multiple runs.
- Improve AI review accuracy and output consistency.
- Introduce structured JSON output for easier processing.
- Add support for more programming languages.
- Introduce secure sandboxed code execution and automated testing.
- Improve result presentation with severity levels and clearer formatting.
- Conduct independent human evaluation with multiple reviewers.

## License

This project was developed for educational and academic purposes.
