"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one fortune-cookie line for a software engineer (at most 120
characters, a single line) to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Standard library only.
"""

import os
from pathlib import Path

FORTUNE = "You will deploy on Friday and nothing will break, which is how you will know the alerts are down."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = FORTUNE.strip()
    assert 1 <= len(text) <= 120, f"fortune is {len(text)} chars, must be 1-120"
    assert "\n" not in text and "\r" not in text, "fortune must be a single line"
    assert text.strip(), "fortune must not be only whitespace"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
