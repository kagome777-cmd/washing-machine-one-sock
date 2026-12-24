"""Washing Machine — one-line make.fun entry.

Writes the washing machine's excuse for eating one sock to
/output/entry.txt. The LINE string is the entry and must stay
byte-for-byte identical; only this header comment may change.
"""
import os

# The entry: the washing machine's excuse for eating one sock — it kept
# the left sock as "rent" because the owner keeps overloading it with the
# same grey hoodie (214 times) and calling that laundry. The line must stay
# byte-for-byte identical; it is written with no trailing newline.
LINE = "I kept the left sock as rent. You've stuffed me with that same grey hoodie 214 times and called it laundry."

OUTPUT_PATH = "/output/entry.txt"

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
