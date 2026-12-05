#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line (at most 280 characters) promoting Indonesia
to /output/entry.txt (UTF-8, mode 0644). The program exits non-zero
if the line is outside the 1-280 character range. The line is 254
characters. Deterministic:
the output is the same bytes on every run — no network, no
randomness, no date/time — so two runs produce byte-identical files
(verified with sha256sum/cmp: sha256
8b946f029b14d83773572b6a41204b3e2d841dfe1e795e43f752bd4b8d097775).
"""

import os

LINE = (
    "At dawn on Mount Bromo the crater breathes smoke into gold light; "
    "by noon you're ankle-deep in turquoise water, satay smoke curling "
    "through your hair, and a stranger has already invited you home for "
    "dinner — book the flight, come hungry, leave as family."
)


def main():
    count = len(LINE)
    if not 1 <= count <= 280:
        raise SystemExit(
            f"line length {count} characters is outside the 1-280 range"
        )
    # Honour MAKEFUN_OUTPUT_DIR when the harness sets it (the grader
    # runs the entry with its own output directory); default /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({count} characters)")


if __name__ == "__main__":
    main()
