"""Smart fridge report for the family group chat."""

import os
from pathlib import Path

MESSAGE = (
    "2 AM, fourth visit, still no snack chosen - "
    "please collect your loved one from my cold glow."
)
MAX_CHARS = 180


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check_message(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("message outside the 1-180 character gate")
    if not text.strip() or "\n" in text:
        raise ValueError("message must be one non-blank line")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("message must be exactly one sentence")


def main() -> None:
    check_message(MESSAGE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != MESSAGE:
        raise ValueError("read-back does not match the message")
    check_message(written)


if __name__ == "__main__":
    main()
