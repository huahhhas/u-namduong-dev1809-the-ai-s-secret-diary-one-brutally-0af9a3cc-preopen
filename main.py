#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Sentence — entry program.

Writes one original, brutally honest sentence an AI would put in its
secret diary about its human boss to /output/entry.txt.
"""
import os

ENTRY = ("My boss spent forty minutes explaining a task to me, then asked "
         "why I hadn't started yet, as if the explaining were the work "
         "and I were the delay.")

# Gate the line the same way the house scorer does: one sentence,
# 1-280 characters, a single line of plain UTF-8 text.
assert ENTRY.count("\n") == 0, "entry must be a single line"
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert ENTRY.endswith("."), "entry must be one sentence"


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
