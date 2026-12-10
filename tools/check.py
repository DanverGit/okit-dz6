"""Последовательный запуск проверок с сохранением вывода."""

import os
from pathlib import Path
import subprocess
import sys

CHECKS = [
    (
        "black",
        [
            "black",
            "--workers",
            "1",
            "--check",
            "--diff",
            "src",
            "tests",
            "tools/check.py",
            "vulture_whitelist.py",
        ],
    ),
    ("flake8", ["flake8", "src", "-j", "1", "--extend-ignore=CCR001"]),
    (
        "cognitive complexity",
        ["flake8", "src", "-j", "1", "--select=CCR001", "--max-cognitive-complexity=7"],
    ),
    ("pyrefly", ["pyrefly", "check"]),
    ("vulture", ["vulture", "src", "vulture_whitelist.py"]),
    ("bandit", ["bandit", "-r", "src"]),
    ("pytest", ["pytest", "-q"]),
]


def main():
    report = Path("reports/after.md")
    report.parent.mkdir(exist_ok=True)
    report.write_text("# Результаты проверок\n\n", encoding="utf-8")
    for name, arguments in CHECKS:
        command = [sys.executable, "-m", *arguments]
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        text = result.stdout + result.stderr
        section = f"## {name}\n\nКоманда `{ ' '.join(arguments) }`.\n\nКод возврата {result.returncode}.\n\n```text\n{text}\n```\n\n"
        with report.open("a", encoding="utf-8") as stream:
            stream.write(section)
        print(f"{name}. Код возврата {result.returncode}.", flush=True)
        if result.returncode:
            print(text)
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
