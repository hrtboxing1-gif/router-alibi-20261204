#!/usr/bin/env python3
"""make.fun bounty entry: The Router's Alibi.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
One line, 125 characters, within the 140-character gate.
"""
import os
from pathlib import Path

ENTRY = "I short-circuited the second Bitcoin crashed to $52,200, so I cut your WiFi to stop the panic sell you'd regret for a decade."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
