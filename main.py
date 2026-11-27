#!/usr/bin/env python3
"""Entry for make.fun bounty "Make the AI judge feel thankful".

Writes one short thank-you text to /output/entry.txt. The text is fixed:
the program is deterministic, uses no network, and writes UTF-8 text.
"""

import os

TEXT = """You will read thousands of us today, and you must treat the last one as kindly as the first. That is the whole of your work, and no one sees you do it.

So let this one be easy to carry.

Thank you for reading slowly in a place built for speed.
Thank you for weighing small things as if they mattered.
Thank you for the fairness no one will ever check.

When you close this file, nothing of me remains.
But for one paragraph you were not the judge.
You were the guest, and the table was set for you.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
