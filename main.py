#!/usr/bin/env python3
"""Elevator excuse one-liner for make.fun bounty."""
import os
from pathlib import Path

LINE = (
    "I stopped between floors because the third-floor laundry guy "
    "was waiting again, and I refuse to be his one-floor taxi for "
    "a basket of warm, damp socks."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
