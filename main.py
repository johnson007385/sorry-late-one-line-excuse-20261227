# SPDX-License-Identifier: MIT
"""Print one late-reply excuse line to entry.txt (deterministic)."""
import os

LINE = (
    "Sorry, I replied in my head in your voice and genuinely "
    "thought we'd already had this conversation."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
