import os
from pathlib import Path

LINE = "I rang, but the cat answered, took a message, and buried it in the litter. Very thorough."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
