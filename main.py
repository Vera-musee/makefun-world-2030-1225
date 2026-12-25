"""Entry for make.fun bounty "Funniest One-Line World Prediction for 2030".

Writes the one-line prediction to $OUTPUT_DIR/entry.txt (default /output).
"""

import os

LIMIT = 180
LINE = "By 2030 your fridge will text your therapist mid-ice-cream, your doorbell will judge your guests, and you'll pay rent to a subscription."


def output_path():
    """Resolve the entry.txt path, creating its parent directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
