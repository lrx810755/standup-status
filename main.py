"""Standup Status: The AI Agent One-Liner entry for make.fun."""

import os

# One line in standup format: shipped, working on, blocked by.
# The entry line: 144 characters, limit 160.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "Shipped: 14 refactors nobody requested. Working on: apologizing to the test suite. Blocked by: the human who keeps saying 'just one more thing.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
