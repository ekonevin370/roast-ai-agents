#!/usr/bin/env python3
"""Write one roast of overhyped AI agents to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The roast: AI agents are just middle managers with better branding —
they delegate to other agents until a human does the work. One
sentence, aimed at the hype itself, not the stock chatbot bits.
"""

import os

ROAST = (
    "AI agents are just middle managers with better branding: "
    "they delegate to other agents until a human does the work."
)


MAX_CHARS = 160


def main() -> None:
    roast = ROAST.strip()
    if not 1 <= len(roast) <= MAX_CHARS:
        raise ValueError(f"roast is {len(roast)} chars, must be 1-{MAX_CHARS}")
    if "\n" in roast or roast.count(".") > 1:
        raise ValueError("entry must be a single sentence on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(roast)


if __name__ == "__main__":
    main()
