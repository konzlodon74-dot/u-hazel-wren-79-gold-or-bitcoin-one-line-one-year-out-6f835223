import os
from pathlib import Path

# One-line verdict: pick a side and defend it in <=140 characters.
LINE = (
    "Bitcoin wins: fixed 21M supply, instant global settlement, "
    "and no vault, mine, or central bank can dilute it."
)

assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

output_path = Path("/output/entry.txt")
os.makedirs(output_path.parent, exist_ok=True)
output_path.write_text(LINE, encoding="utf-8")

print(LINE)
print(len(LINE))
