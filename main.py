#!/usr/bin/env python3
"""One Funny Line — writes one funny line to /output/entry.txt.

Entry for make.fun's "One Funny Line" bounty: one short funny line,
1-200 UTF-8 characters per the gate. Python stdlib only, deterministic:
every run writes the same bytes. Output dir comes from
$MAKEFUN_OUTPUT_DIR, falling back to /output, then ./output locally.
"""

import os

LINE = (
    "I set five alarms to become a morning person; now all five "
    "watch me sleep like disappointed parents."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
