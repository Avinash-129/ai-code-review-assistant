
from backend.services.static_analysis import analyze_java_code

sample_code = """
public class PmdTest {
    public static void main(String[] args) {
        if (true) {
            System.out.println("This condition is always true");
        }

        System.out.println("Hello World");
    }
}
"""

print("Running PMD Java analysis...\n")

result = analyze_java_code(sample_code)

print("========== PMD RESULTS ==========")
print("Success:", result["success"])
print("Tool:", result["tool"])
print("Total issues:", result.get("total_issues", 0))

for issue in result.get("issues", []):
    print("\nSeverity:", issue["severity"])
    print("Rule:", issue["code"])
    print("Line:", issue["line"])
    print("Message:", issue["message"])

if "error" in result:
    print("Error:", result["error"])
