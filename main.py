"""The One-Sentence Debugging Rule.

Writes the entry text to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3 standard library only.
"""

import os

ENTRY = (
    "When a bug won't reproduce, the bug is in your setup, not your code: "
    "diff the environment, the data, and the state before you change a line of code."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
