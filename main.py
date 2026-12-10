"""Submission: Write the Letter a Friend Needs After Their First Crypto Mistake."""

import os

ENTRY = "Hey, breathe. My first mistake was buying a coin because a stranger online sounded sure — I lost $40 in a weekend and felt stupid for a month. The lesson I kept: if you can't write down in one sentence why you're buying, don't buy. Not a thread, not a hunch — one sentence. I still have mine taped to my monitor. You don't have to quit crypto; you have to stop letting FOMO write the cheques. The money's gone, the lesson isn't."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
