import os

# one line, at most 200 characters (competition limit)
parts = [
    "I didn't skip the meeting \u2014 ",
    "my calendar flagged it 'optional' ",
    "and my willpower signed that as a legally binding contract.",
]
line = "".join(parts)
assert len(line) <= 200, "line exceeds the 200-character limit"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
