import os

LINE = (
    "Out of office: my human is on vacation and left me in charge. "
    "Your email will be sat on, judged, and knocked off the counter; "
    "replies resume when the treats do."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
