#!/usr/bin/env python3
"""Write one real-life error message to /output/entry.txt.

One sentence, at most 25 words and 180 characters, with error code.
"""

import os

LINE = (
    "Error 404: matching sock not found — the dryer has promoted "
    "the survivor to single parent of the sock drawer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
