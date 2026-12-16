from backend.services.static_analysis import analyze_cpp_code

sample_code = """
#include <iostream>
using namespace std;

int main() {
    int x;
    cout << x << endl;
    return 0;
}
"""

print("Running Cppcheck analysis...\n")

result = analyze_cpp_code(sample_code)

print("========== CPPCHECK RESULTS ==========")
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
