"""Write the most honest README warning to /output/entry.txt.

Reads MAKEFUN_OUTPUT_DIR when set (the make.fun sandbox hands the entry
its output directory that way); otherwise falls back to /output.
"""

import os
import sys

WARNING = (
    "WARNING: This repository is held together by a cron job nobody is "
    "allowed to touch, three environment variables nobody remembers "
    "setting, and the fading memory of a developer who left in 2019."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = WARNING.strip()
    if not (1 <= len(text) <= 240):
        print(f"entry is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
