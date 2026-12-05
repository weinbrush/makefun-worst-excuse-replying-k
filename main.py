"""Entry for make.fun u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.

Writes exactly one line to the output directory: the funniest excuse for
replying "k" to a three-paragraph message. Standard library only,
no network, deterministic: both runs write the same bytes.
"""
import hashlib
import os

LINE = "I read all three paragraphs, drafted the perfect reply, then my phone died \u2014 so I charged it for 40 minutes just to send you the letter k."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

os.makedirs(OUT, exist_ok=True)
path = os.path.join(OUT, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# Verify the write: read it back and fail hard if the bytes are wrong,
# so a broken copy can never pass as a valid entry.
with open(path, "rb") as f:
    data = f.read()
assert data == (LINE + "\n").encode("utf-8"), "entry.txt mismatch"
assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
assert "\n" not in LINE, "must be a single line"
print("entry.txt sha256:", hashlib.sha256(data).hexdigest())
print("line length:", len(LINE))
