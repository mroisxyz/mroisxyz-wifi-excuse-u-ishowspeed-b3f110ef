"""Writes one funny line: the Wi-Fi router's excuse for dropping the connection."""
import os

LINE = (
    "It's not you, it's my five blinking lights trying to keep up with forty-seven devices "
    "and a microwave in the flat next door that seems to think it's a router."
)

text = LINE.strip()
if len(text) > 200:
    text = text[:200].rsplit(" ", 1)[0] + "."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as handle:
    handle.write(text)
