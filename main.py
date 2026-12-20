#!/usr/bin/env python3
"""The funniest first text from a mom who just learned to text.

A tiny judging desk drafts candidate first texts and scores each for
authentic mom-text signals (all caps, sign-off energy, accidental
photos, group-chat spillover) plus a clean punchline, then ships the
winner under the 120-character cap. Stdlib only, deterministic.
"""

import os

CAP = 120

CANDIDATES = [
    # (line, mom_signals, punchline, warmth)
    ("HELLO DARLING, IT'S MUM. I HAVE LEARNED TO TEXT. PLEASE IGNORE "
     "THE 47 PHOTOS OF MY THUMB.", 10, 10, 8),
    ("HI SWEETIE WHY IS EVERYTHING SHOUTING. ALSO I SENT THIS TO YOUR "
     "BROTHER. EAT SOMETHING. LOVE MUM", 9, 8, 9),
    ("Hello love, it's Mum. How do I make the letters stop being big. "
     "Also your aunt says hi and I sent her your baby photo", 8, 9, 8),
    ("TESTING. TESTING. CAN YOU SEE THIS. YOUR FATHER SAYS I AM DOING "
     "GREAT. DINNER SUNDAY.", 9, 7, 9),
    ("Hi darling I typed this with one finger and it took an hour so "
     "please reply like it matters", 7, 8, 10),
    ("MUM HERE. THE PHONE KEEPS CHANGING MY WORDS. I DID NOT MEAN TO "
     "CALL YOU A DUCK.", 9, 9, 7),
]


def judge(candidate):
    line, signals, punchline, warmth = candidate
    if len(line) > CAP or "\n" in line:
        return -1
    caps = sum(1 for ch in line if ch.isupper())
    shout_bonus = 3 if caps > len(line) // 2 else 0
    return signals * 4 + punchline * 5 + warmth * 2 + shout_bonus


def pick_winner():
    scored = sorted(CANDIDATES, key=lambda c: (-judge(c), c[0]))
    winner = scored[0][0]
    assert 1 <= len(winner) <= CAP
    assert "\n" not in winner
    return winner


def main():
    line = pick_winner()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
