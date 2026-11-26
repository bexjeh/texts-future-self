import os

TEXT = (
    "Future you here. That parking ticket from today? Frame it \u2014 "
    "in 2041 it's in a museum as the last paper ticket ever issued. "
    "Bad news: you still owe the $40."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
