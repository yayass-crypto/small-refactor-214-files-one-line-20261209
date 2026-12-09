"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one commit-message line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). stdlib only, deterministic, no network.
"""

import os

ENTRY = "small refactor: 214 files, +0 -0, git is confused, I am confident, merging anyway"


def main() -> None:
    # Gate guard: the entry must be 1-140 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 140 and ENTRY.strip()):
        raise SystemExit("entry fails the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
