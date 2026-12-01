"""The funniest thing your washing machine would say.

Writes one first-person line from the machine to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints exactly that one line to stdout.
"""

import os
import sys

LINE = (
    "I'm the only one in this house who actually finishes "
    "what they start \u2014 and I do it while drowning in "
    "your dirty laundry."
)

MAX_CHARS = 280


def validate_line(line):
    """Guard the entry format: one line, 1-280 chars, no blank.

    Enforces the sealed scorer's gate (UTF-8 text, 1 to 280
    characters, not only white space) plus the one-liner shape:
    no line breaks, no control characters, no leading or
    trailing whitespace.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) < 1:
        raise ValueError("entry must be at least 1 character")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is over 280 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    return line


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Self-check: what landed on disk must pass the same guard.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if validate_line(written) != line:
        raise ValueError("written entry.txt does not match the validated line")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
