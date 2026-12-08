#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Pure standard library; deterministic output.
"""

import os

LINE = "Take the smallest honest step today: one call, one page, one walk, and let finishing it prove you can start again."


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"line must be 1-120 chars, got {len(text)}"
    assert text == text.strip() and text, "line must not be only whitespace"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
