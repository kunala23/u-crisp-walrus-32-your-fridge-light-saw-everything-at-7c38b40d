"""Fridge-light one-liner entry.

The program writes exactly one line, spoken by the fridge light at
3 a.m., to entry.txt inside MAKEFUN_OUTPUT_DIR (or /output).
"""

import os
from pathlib import Path

LINE = (
    "I'm the fridge light: I saw you eat Maya's cold lasagna at 3 a.m. "
    "whispering 'evening the edges'; blame the cat at breakfast — "
    "I light evidence, not alibis."
)

# Every element the brief asks for, checked before anything is written:
# the speaker, the hour, a concrete leftover, a mumbled excuse, a named
# culprit for breakfast, and a closing turn after the dash.
REQUIRED_FRAGMENTS = (
    "fridge light",
    "3 a.m.",
    "cold lasagna",
    "evening the edges",
    "blame the cat at breakfast",
    "evidence, not alibis",
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, limit is 160")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be one non-blank line")
    missing = [part for part in REQUIRED_FRAGMENTS if part not in line]
    if missing:
        raise ValueError(f"line is missing required beats: {missing}")
    if line.index("—") < line.index("breakfast"):
        raise ValueError("the turn must come after the breakfast blame")


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    validate(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
