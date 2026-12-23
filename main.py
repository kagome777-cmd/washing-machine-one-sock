import os

LINE = "I kept the left sock as rent. You've stuffed me with that same grey hoodie 214 times and called it laundry."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
