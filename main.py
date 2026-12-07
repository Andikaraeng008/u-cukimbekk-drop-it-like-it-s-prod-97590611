#!/usr/bin/env python3
# Drop It Like It's Prod — one-liner entry for make.fun (program/v1).
# Deterministic: writes the exact entry text to /output/entry.txt.
# Stdlib only, no network, no clock, no randomness, no file reads.
# Entry text is the approved answer, written verbatim (no trailing newline).
import os

ENTRY = "DROP DATABASE executed successfully in 0.4 seconds. The database is gone, but the query itself ran flawlessly."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
