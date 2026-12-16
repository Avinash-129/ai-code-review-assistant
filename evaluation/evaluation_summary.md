
# Evaluation Summary
## AI Code Review and Programming Assistant

### 1. Evaluation Objective

The objective of this evaluation is to assess the ability of the proposed system to identify programming errors, detect code-quality issues, and provide useful corrections across Python, C++, and Java.

The system combines static analysis tools with Google's Gemini API.

The evaluation focuses on:
- Detection of predefined programming issues.
- Identification of false positives and false negatives.
- Comparison of static analysis, AI-based review, and the hybrid approach.
- Quality and usefulness of AI-generated explanations and corrections.

### 2. Test Dataset

A total of 9 test cases were created.

| Language | Test Cases | Purpose |
|---|---:|---|
| Python | 3 | Clean code, unused variable, division by zero |
| C++ | 3 | Clean code, uninitialized variable, integer division |
| Java | 3 | Clean code, unconditional if statement, integer division |
| **Total** | **9** | |

The dataset includes 3 clean-code examples and 6 examples containing predefined programming issues.

The ground-truth annotations were stored in `evaluation/ground_truth.json`.

### 3. Static Analysis Results

The following results were obtained using the respective static analysis tools.

| Test ID | Language | Expected Issue | Issues Detected |
|---|---|---|---:|
| PY01 | Python | Clean code | 0 |
| PY02 | Python | Unused variable | 1 |
| PY03 | Python | Division by zero | 0 |
| CPP01 | C++ | Clean code | 0 |
| CPP02 | C++ | Uninitialized variable | 2 |
| CPP03 | C++ | Integer division | 0 |
| JAVA01 | Java | Clean code | 0 |
| JAVA02 | Java | Unconditional if statement | 1 |
| JAVA03 | Java | Integer division | 0 |

**Total raw static analysis findings: 4**

Observations:

- Ruff successfully detected the unused Python variable.
- Cppcheck detected two findings related to the uninitialized C++ variable. Both findings correspond to one underlying ground-truth issue.
- PMD detected the unconditional if statement in Java.
- Static analyzers did not detect the division-by-zero issue or integer-division issues in the selected test cases.

#### 3.1 Static Analysis Performance Metrics

The following metrics were calculated using manually normalized predictions and ground-truth annotations.

| Tool | Precision | Recall | F1-score | Exact-match Accuracy |
|---|---:|---:|---:|---:|
| Ruff | 100% | 50% | 66.67% | 66.67% |
| Cppcheck | 100% | 50% | 66.67% | 66.67% |
| PMD | 100% | 50% | 66.67% | 66.67% |

Each static analysis tool was evaluated on the three test cases corresponding to its programming language.

The results indicate that the tools accurately identified the issues they detected but missed some predefined issues.

### 4. Gemini AI Evaluation

Gemini successfully generated reviews for all 9 test cases.

Important observations:

- PY02: Correctly identified the unused variable.
- PY03: Correctly identified the potential ZeroDivisionError.
- CPP02: Correctly identified the uninitialized variable.
- CPP03: Correctly identified the integer division problem.
- JAVA02: Correctly identified the unnecessary unconditional if statement.
- JAVA03: Correctly identified the integer division problem.

For clean code examples, Gemini generally recognized that no significant programming errors existed, although it sometimes suggested optional improvements.

#### 4.1 False Positive Observed

In PY01, Gemini incorrectly reported an indentation inconsistency even though the original dataset code was correctly formatted and syntactically valid.

Additional prompt instructions were introduced to reduce false positives. However, the indentation warning persisted.

This demonstrates that generative AI models can occasionally produce inaccurate findings despite explicit review instructions.

#### 4.2 Gemini Performance Metrics

| Metric | Result |
|---|---:|
| True Positives (TP) | 6 |
| False Positives (FP) | 1 |
| False Negatives (FN) | 0 |
| Precision | 85.71% |
| Recall | 100% |
| F1-score | 92.31% |
| Exact-match Accuracy | 88.89% |

Gemini detected all six predefined issues but also produced one false positive.

The results are based on one evaluation run per test case and should be considered preliminary.

### 5. Hybrid System Evaluation

The project combines static analysis and AI-based code review.

The hybrid system uses the combined findings of Ruff, Cppcheck, PMD, and Gemini.

The evaluation demonstrated that:

- Static analysis provides structured findings for specific programming rules.
- Gemini can identify certain logical and runtime problems that the selected static analyzers missed.
- Combining both approaches provides broader review coverage than relying exclusively on static analysis.

#### 5.1 Hybrid Performance Metrics

| Metric | Result |
|---|---:|
| True Positives (TP) | 6 |
| False Positives (FP) | 1 |
| False Negatives (FN) | 0 |
| Precision | 85.71% |
| Recall | 100% |
| F1-score | 92.31% |
| Exact-match Accuracy | 88.89% |

The hybrid system achieved the same measured results as Gemini in this particular dataset.

This happened because Gemini already detected all six predefined issues, while the static analyzers did not identify any additional ground-truth issues.

Therefore, these results do not demonstrate a measurable improvement over Gemini alone. A larger dataset is required to establish whether combining the approaches improves overall performance.

### 6. Human Evaluation

A rubric-based assessment was used to evaluate the quality of Gemini's generated reviews across all nine test cases.

Four criteria were assessed using a five-point scale:

- Correctness
- Explanation quality
- Suggestion relevance
- Corrected code quality

#### 6.1 Human Evaluation Results

| Criterion | Average Score |
|---|---:|
| Correctness | 4.44/5 |
| Explanation Quality | 4.33/5 |
| Suggestion Relevance | 4.00/5 |
| Corrected Code Quality | 4.22/5 |
| **Overall Average** | **4.25/5** |

The results indicate that the generated reviews generally provided accurate issue identification and understandable explanations.

Suggestion relevance received the lowest average score, partly because Gemini sometimes provided optional improvements that were not necessary.

Corrected code quality was also affected by incomplete or malformed suggestions in some clean-code reviews.

**Evaluation note:** These scores are provisional rubric-based ratings assigned during project evaluation using the recorded review observations. They were not collected through an independent user study or from multiple human evaluators.

### 7. Error Analysis

The evaluation revealed several differences between the static analysis tools and Gemini.

| Test Case | Static Analysis | Gemini | Observation |
|---|---|---|---|
| PY01 | No issue | False positive | Incorrect indentation warning |
| PY02 | Correct detection | Correct detection | Both identified the unused variable |
| PY03 | Missed issue | Correct detection | Gemini identified division by zero |
| CPP01 | No issue | No major defect | Gemini suggested an optional improvement |
| CPP02 | Correct detection | Correct detection | Both identified the uninitialized variable |
| CPP03 | Missed issue | Correct detection | Gemini identified integer division |
| JAVA01 | No issue | No major defect | Gemini provided some optional style suggestions |
| JAVA02 | Correct detection | Correct detection | Both identified the unnecessary condition |
| JAVA03 | Missed issue | Correct detection | Gemini identified integer division |

Key findings:

1. Gemini detected all six predefined programming issues.
2. Gemini produced one false positive in the clean Python example.
3. Static analyzers missed three predefined issues involving runtime or logical behavior.
4. Cppcheck produced two raw findings for one underlying uninitialized-variable issue.
5. Optional AI-generated suggestions sometimes reduced the usefulness of reviews for otherwise clean code.

### 8. Evaluation Methodology and Limitations

The quantitative metrics were calculated using ground-truth annotations and manually normalized predictions.

The following formulas were used:

- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- F1-score = 2 × Precision × Recall / (Precision + Recall)
- Exact-match accuracy = Correctly classified test cases / Total evaluated test cases

The evaluation has several limitations:

1. The dataset uses only 9 test cases, which is insufficient to establish general accuracy.
2. Each programming language is represented by only three test cases.
3. Gemini may produce false positives or unnecessary suggestions.
4. Gemini responses may vary between evaluation runs.
5. Static analysis tools cannot detect every logical or runtime error.
6. The system does not execute submitted source code.
7. Predictions were manually annotated and normalized rather than automatically extracted from every raw tool response.
8. The rubric-based scores are provisional and do not represent an independent human study.
9. The evaluation does not currently measure machine-readable output validity because Gemini generates free-form review responses.

Consequently, the reported metrics should be interpreted as preliminary results for the selected dataset rather than general measures of real-world performance.

### 9. Future Improvements

- Expand the dataset with more test cases and edge cases.
- Introduce automated extraction and normalization of analyzer findings.
- Evaluate the system across multiple runs to measure consistency.
- Improve AI prompts and output consistency.
- Introduce structured JSON output for easier processing.
- Add support for additional programming languages.
- Introduce secure sandboxed testing in a future version.
- Improve the frontend with clearer severity indicators and formatted review results.
- Conduct independent human evaluation with multiple reviewers.
- Investigate ways to reduce false positives and unnecessary suggestions.

### 10. Conclusion

The evaluation demonstrates the feasibility of combining static analysis tools with generative AI to build a programming assistant for Python, C++, and Java.

Static analysis successfully detected several predefined programming issues, while Gemini identified additional logical and runtime problems that the selected static analysis tools missed.

Gemini and the hybrid system both achieved an F1-score of 92.31% and an exact-match accuracy of 88.89% on the selected nine-case dataset.

The rubric-based review assessment produced an overall average score of 4.25 out of 5.

Although the results are promising, the system still has limitations, particularly occasional false positives, inconsistent suggestions, and limited dataset coverage.

Overall, the project provides a useful foundation for automated code review and programming assistance by combining rule-based static analysis with generative AI.
