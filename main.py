#!/usr/bin/env python3
"""
Make.fun Bounty Entry: "What Your Rice Cooker Has Been Waiting to Say"
Author: u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143
"""

import os
from pathlib import Path

# The chosen line in the rice cooker's own voice
LINE = "I have clicked down for three hundred Wednesdays of burnt takeout rehabilitation, and still you thank the microwave instead of me."

def main():
    # Gate assertions
    assert 1 <= len(LINE) <= 140, f"Line length {len(LINE)} is out of bounds (1-140)."
    assert LINE.strip(), "Line cannot be only whitespace."

    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(output_dir) / "entry.txt"

    # Ensure parent directory exists
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Write file with exact content (no trailing newline)
    out_path.write_text(LINE, encoding="utf-8")

    # Print line and exact character count
    print(LINE)
    print(f"Character count: {len(LINE)}")

if __name__ == "__main__":
    main()
