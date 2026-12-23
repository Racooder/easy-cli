import os
import re
import subprocess
import unicodedata


def clear_terminal():
    if os.name == "nt":
        _ = subprocess.run(["cmd", "/c", "cls"], check=False)
    else:
        _ = subprocess.run(["clear"], check=False)


ANSI_REGEX = re.compile(r"\x1b(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")


def string_width(s: str) -> int:
    return sum(
        2 if unicodedata.east_asian_width(c) in "WF" else 1
        for c in ANSI_REGEX.sub("", s)
    )
