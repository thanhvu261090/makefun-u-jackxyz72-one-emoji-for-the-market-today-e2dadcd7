"""One Emoji for the Market Today.

The market today (6 December 2026) is a bloodbath: crypto crashed hard
on quantum fears, Bitcoin post-crash near $42,000, ETH bouncing off a
$1,243 low. One glyph says it all: a single drop of blood.
"""

import os

EMOJI = "\U0001fa78"  # 🩸 DROP OF BLOOD — the market is bleeding out today
# One glyph, no words: the brief forbids anything else in the entry file.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    print(EMOJI)


if __name__ == "__main__":
    main()
