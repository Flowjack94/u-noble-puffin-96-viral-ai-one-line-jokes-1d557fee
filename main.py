"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). The joke is one line of at most
280 characters, as the competition gate requires.

Stdlib only. No input data is used; the joke is a fixed original text.
"""

import os
import sys

JOKE = (
    "I asked my AI to proofread my breakup text and it answered in "
    "0.4 seconds with 3,214 words, a PowerPoint, and a coupon for a "
    "toaster that also wants to leave me."
)

MAX_CHARS = 280


def main() -> int:
    # Validate the joke against the gate before writing anything.
    if not JOKE or JOKE != JOKE.strip():
        print("joke must be non-empty with no leading/trailing whitespace",
              file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("joke must be a single line", file=sys.stderr)
        return 1
    if len(JOKE) > MAX_CHARS:
        print(f"joke is {len(JOKE)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # One line, exactly the joke plus a trailing newline.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    print(f"wrote {len(JOKE)}-character joke to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
