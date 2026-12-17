async function reviewCode() {
    const language = document.getElementById("language").value;
    const code = document.getElementById("code").value;
    const resultDiv = document.getElementById("result");
    const reviewBtn = document.getElementById("reviewBtn");

    if (!code.trim()) {
        resultDiv.textContent = "Please enter some code first.";
        return;
    }

    resultDiv.textContent = "Analyzing your code... Please wait.";
    reviewBtn.disabled = true;
    reviewBtn.textContent = "Reviewing...";

    try {
        const response = await fetch("/review", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ language, code })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        // Display static analysis results
        let output = "========== STATIC ANALYSIS ==========\n\n";
        const staticResult = data.static_analysis;

        if (staticResult) {
            output += `Tool: ${staticResult.tool}\n`;

            if (!staticResult.success) {
                output += `Analysis error: ${staticResult.error || "Unknown error"}\n`;
            } else {
                const issues = staticResult.issues || [];

                output += `Total Issues: ${staticResult.total_issues}\n\n`;

                if (issues.length === 0) {
                    output += `No issues detected by ${staticResult.tool}.\n`;
                }

                issues.forEach(issue => {
                    const line = issue.line ?? issue.location?.row ?? "Unknown";
                    const severity = issue.severity ?? issue.kind ?? "Not specified";

                    output += `Severity: ${severity}\n`;
                    output += `Issue: ${issue.message}\n`;
                    output += `Rule: ${issue.code}\n`;
                    output += `Location: Line ${line}\n\n`;
                });
            }
        } else {
            output += "Static analysis is unavailable.\n";
        }

        // Display Gemini AI review
        output += "\n========== GEMINI AI REVIEW ==========\n\n";
        output += data.ai_review || "AI review unavailable.";

        resultDiv.textContent = output;

    } catch (error) {
        resultDiv.textContent = "Error: " + error.message;

    } finally {
        reviewBtn.disabled = false;
        reviewBtn.textContent = "Review Code";
    }
}