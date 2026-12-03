import os

# One-line excuse for being late to work: a deadpan, believable holdup
# with a legalistic punchline. 83 characters, inside the 1-140 gate.
ENTRY = "Sorry I'm late — a goose took the crosswalk, and I believe it had the right of way."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
