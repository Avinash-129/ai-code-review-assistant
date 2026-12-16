import json
import os
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET


# Cppcheck installation path
CPPCHECK_PATH = r"C:\Program Files\Cppcheck\cppcheck.exe"

# PMD installation path
PMD_PATH = (
    r"C:\pmd-bin-7.30.0\pmd-bin-7.30.0\bin\pmd.bat"
)


def analyze_python_code(code):
    """Analyze Python code using Ruff."""

    try:
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "ruff",
                "check",
                "--output-format",
                "json",
                "--stdin-filename",
                "submitted_code.py",
                "-"
            ],
            input=code,
            capture_output=True,
            text=True,
            timeout=10
        )

        findings = json.loads(result.stdout or "[]")

        return {
            "success": True,
            "tool": "Ruff",
            "total_issues": len(findings),
            "issues": findings
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "tool": "Ruff",
            "error": "Static analysis timed out."
        }

    except (json.JSONDecodeError, OSError) as error:
        return {
            "success": False,
            "tool": "Ruff",
            "error": str(error)
        }


def analyze_cpp_code(code):
    """Analyze C++ code using Cppcheck."""

    cppcheck_path = shutil.which("cppcheck") or CPPCHECK_PATH

    if not os.path.isfile(cppcheck_path):
        return {
            "success": False,
            "tool": "Cppcheck",
            "error": "Cppcheck executable not found."
        }

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".cpp",
            encoding="utf-8",
            delete=False
        ) as temp_file:
            temp_file.write(code)
            temp_path = temp_file.name

        result = subprocess.run(
            [
                cppcheck_path,
                "--enable=warning,style,performance,portability",
                "--language=c++",
                "--quiet",
                "--template={severity}|{id}|{line}|{message}",
                temp_path
            ],
            capture_output=True,
            text=True,
            timeout=15
        )

        output = result.stdout + "\n" + result.stderr
        findings = []

        for line in output.splitlines():
            parts = line.split("|", 3)

            if len(parts) == 4:
                severity, rule, line_number, message = parts

                findings.append({
                    "severity": severity,
                    "code": rule,
                    "line": line_number,
                    "message": message
                })

        return {
            "success": True,
            "tool": "Cppcheck",
            "total_issues": len(findings),
            "issues": findings
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "tool": "Cppcheck",
            "error": "Static analysis timed out."
        }

    except OSError as error:
        return {
            "success": False,
            "tool": "Cppcheck",
            "error": str(error)
        }

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


def analyze_java_code(code):
    """Analyze Java code using PMD."""

    if not os.path.isfile(PMD_PATH):
        return {
            "success": False,
            "tool": "PMD",
            "error": "PMD executable not found."
        }

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".java",
            encoding="utf-8",
            delete=False
        ) as temp_file:
            temp_file.write(code)
            temp_path = temp_file.name

        result = subprocess.run(
            [
                "cmd",
                "/c",
                PMD_PATH,
                "check",
                "-d",
                temp_path,
                "-R",
                "category/java/errorprone.xml",
                "-f",
                "xml",
                "--no-progress",
                "--no-fail-on-violation"
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        root = ET.fromstring(result.stdout or "<pmd></pmd>")
        findings = []

        for violation in root.findall(".//{*}violation"):
            findings.append({
                "severity": violation.attrib.get("priority", "unknown"),
                "code": violation.attrib.get("rule", "unknown"),
                "line": violation.attrib.get("beginline", "unknown"),
                "message": (violation.text or "").strip()
            })

        if result.returncode != 0:
         return {
        "success": False,
        "tool": "PMD",
        "error": (
            result.stderr.strip()
            or result.stdout.strip()
            or "PMD analysis failed."
        )
        }

        return {
            "success": True,
            "tool": "PMD",
            "total_issues": len(findings),
            "issues": findings
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "tool": "PMD",
            "error": "Static analysis timed out."
        }

    except (ET.ParseError, OSError) as error:
        return {
            "success": False,
            "tool": "PMD",
            "error": str(error)
        }

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


def analyze_code(code, language):
    """Select the appropriate analyzer based on language."""

    analyzers = {
        "python": analyze_python_code,
        "cpp": analyze_cpp_code,
        "java": analyze_java_code
    }

    analyzer = analyzers.get(language.lower())

    if analyzer is None:
        return {
            "success": False,
            "tool": "None",
            "error": "Unsupported programming language."
        }

    return analyzer(code)
