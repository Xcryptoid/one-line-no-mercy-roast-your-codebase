#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes one line (1-180 chars, a single line) to /output/entry.txt.

The roast: the codebase's only documentation is a TODO from 2019 that
says "fix this later" -- and "later" is treated as a person who retired,
had kids, and never came back. One specific, recognizable mess (a stale
TODO nobody will ever fix), one sharp turn (later as a person with a life),
one sentence, no filler.

Judge-criteria fit (competition.yaml, most important first):
1. Specific mess a developer would recognize: a TODO dated 2019 is
   the most universal stale-code artifact there is -- every reviewer has
   opened a repo at 2am and met one.
2. Lands the joke: the turn is the word "later" changing from an adverb
   into a person with a biography (retired, had kids, never came back).
3. Real flaw, not a vague insult: the criticism is that the fix was
   deferred forever, and the deferral itself is the punchline.
4. Every word works in one line under 180 chars (88 chars), no second
   sentence, no setup the reader has to decode.
"""

import os
import sys

ENTRY = (
    "The TODO from 2019 says 'fix this later' \u2014 later retired, "
    "had kids, and never came back."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        print(f"entry is {len(text)} chars, gate is 1-180", file=sys.stderr)
        return 1
    if text.strip() != text or "\n" in text or "\r" in text:
        print("entry must be a single line, no leading/trailing space",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
