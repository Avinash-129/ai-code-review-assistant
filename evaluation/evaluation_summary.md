
# Evaluation Summary
## AI Code Review and Programming Assistant

### 1. Evaluation Objective

The objective of this evaluation is to assess the ability of the proposed system to identify programming errors, detect code-quality issues, and provide useful corrections across Python, C++, and Java.

The system combines static analysis tools with Google's Gemini API.

### 2. Test Dataset

A total of 9 test cases were created:

| Language | Test Cases | Purpose |
|---|---:|---|
| Python | 3 | Clean code, unused variable, division by zero |
| C++ | 3 | Clean code, uninitialized variable, integer division |
| Java | 3 | Clean code, unconditional if statement, integer division |
| **Total** | **9** | |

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

**Total static analysis findings: 4**

Observations:

- Ruff successfully detected the unused Python variable.
- Cppcheck detected issues related to the uninitialized C++ variable.
- PMD detected the unconditional if statement in Java.
- Static analyzers did not detect the logical issues involving division by zero and integer division in the selected test cases.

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

**False Positive Observed:**

In PY01, Gemini incorrectly reported an indentation inconsistency even though the original dataset code was correctly formatted and syntactically valid.

Additional prompt instructions were introduced to reduce false positives. However, the indentation warning persisted.

This demonstrates that generative AI models can occasionally produce inaccurate findings despite explicit review instructions.

### 5. Hybrid System Evaluation

The project combines static analysis and AI-based code review.

The evaluation demonstrated that:

- Static analysis provides structured findings for specific programming rules.
- Gemini can identify certain logical and runtime problems that the selected static analyzers missed.
- Combining both approaches provides broader review coverage than relying exclusively on either approach.

### 6. Limitations

1. The evaluation uses only 9 test cases, which is insufficient to establish general accuracy.
2. Gemini may produce false positives or unnecessary suggestions.
3. Static analysis tools cannot detect every logical or runtime error.
4. Gemini responses may vary between evaluation runs.
5. The system does not execute submitted source code.
6. Results require human verification before applying suggested corrections.

### 7. Future Improvements

- Expand the dataset with more test cases and edge cases.
- Introduce automated evaluation metrics such as precision, recall, and F1-score.
- Improve AI prompts and output consistency.
- Add support for additional programming languages.
- Introduce secure sandboxed testing in a future version.
- Improve the frontend with clearer severity indicators and formatted review results.

### 8. Conclusion

The evaluation demonstrates the feasibility of combining static analysis tools with generative AI to build a programming assistant for Python, C++, and Java.

Static analysis successfully detected several predefined programming issues, while Gemini identified additional logical and runtime problems.

Although the system has limitations, particularly occasional false positives from AI-generated reviews, the hybrid approach provides a useful foundation for automated code review and programming assistance.
