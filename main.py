"""Write the selected one-line alarm clock excuse."""

import os
from pathlib import Path

LINE = "I rang, but the cat answered, took a message, and buried it in the litter. Very thorough."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
entry_path = output_dir / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
assert entry_path.read_text(encoding="utf-8") == LINE + "\n"
assert 1 <= len(LINE) <= 100
