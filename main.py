"""One sentence: the small lie told over a basket of clean laundry every morning.

The basket is stepped over, the promise is made, and then the speaker goes back to the
basket, which is what the promise was worth. The sentence never says so itself: the
checks below keep those three steps in order and keep any comment out of the line.
"""

import os
import re
import sys
from pathlib import Path

LIMIT = 240

BASKET = "Every morning I step over the basket of clean laundry in the hall"
PROMISE = "and tell myself I'll fold it tonight"
RETURN = "then go back and dig today's socks out of it"
SENTENCE = f"{BASKET} {PROMISE}, {RETURN}."


def problems(sentence):
    """What would break the brief, or give the ending away."""
    if not 1 <= len(sentence) <= LIMIT:
        yield f"{len(sentence)} characters, the limit is {LIMIT}"
    if not sentence.isprintable() or sentence != " ".join(sentence.split()):
        yield "it has to sit on one line without stray spaces"
    if re.findall(r"[.!?;]", sentence) != ["."] or not sentence.endswith("."):
        yield "it has to be exactly one sentence, closed by its only full stop"
    if not sentence.startswith("Every morning "):
        yield "once is an accident, the habit makes it a lie: it opens on every morning"
    steps = [sentence.find(part) for part in ("step over", "clean laundry", "fold it tonight", "go back", "socks")]
    if -1 in steps or steps != sorted(steps):
        yield "step over it, promise, come back for socks: in that order"
    if not sentence.endswith("socks out of it."):
        yield "it has to stop at the socks"
    if re.search(r"\b(lie|lying|because)\b|[\u2013\u2014]", sentence):
        yield "a voice in a hallway: no dash, and nobody calls it a lie or explains it"


def main():
    found = list(problems(SENTENCE))
    if found:
        sys.exit("; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(SENTENCE.encode("utf-8"))
    print(f"{len(SENTENCE)} of {LIMIT} characters")


if __name__ == "__main__":
    main()
