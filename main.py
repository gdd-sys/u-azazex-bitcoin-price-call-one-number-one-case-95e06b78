#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single <=280-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

Pure Python 3.13 standard library, no network access: the forecast text
is fixed in this file, grounded in market data observed on 4 Dec 2026
(see README.md for the evidence and the reasoning).
"""

import os
import sys

ENTRY = (
    "BTC/USD: $54,200 at 21:00 WIB, 5 Dec 2026. "
    "The 3 Dec crash ($59,400 to a $50,903 low) on US quantum warnings "
    "and $2.6B liquidations exhausts near $53,000 support; dip-buying "
    "lifts BTC toward $55,500 resistance, which caps it. "
    "A close below $50,900 breaks the call \u2014 then $48,000."
)

MAX_CHARS = 280


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    # The grader provides a writable /output directory. Locally it may
    # not exist or be writable, so fall back to ./output/entry.txt.
    targets = ["/output/entry.txt"]
    repo_output = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output", "entry.txt")
    targets.append(repo_output)

    last_error = None
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            print(f"wrote {len(text)} characters to {path}")
            return 0
        except OSError as exc:  # pragma: no cover - environment dependent
            last_error = exc
    print(f"could not write entry: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
