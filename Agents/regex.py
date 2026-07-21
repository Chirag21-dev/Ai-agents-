import re
from langchain.tools import tool

@tool
def extract_errors(log_file: str) -> str:
    """
    Extract ERROR and WARN logs from a log file.
    """
    with open(log_file, "r") as f:
        logs = f.read()

    pattern = r"^.*(ERROR|WARN).*$"
    matches = re.findall(pattern, logs, re.MULTILINE)

    error_lines = re.finditer(pattern, logs, re.MULTILINE)

    return "\n".join(match.group() for match in error_lines)
