"""One sentence: the small lie told over a cup of coffee every morning.

The promise comes first, in the words it is made in. What disproves it is an object:
yesterday's mug, still full, still in the microwave. The sentence never says "lie",
so the checks make sure both mugs are there and that the full one comes second.
"""

import os
import re
import sys
from pathlib import Path

LIMIT = 240

PROMISE = "This one I'll drink while it's hot"
HABIT = "I tell myself every morning"
EVIDENCE = "taking yesterday's full mug out of the microwave to make room"
SENTENCE = f"{PROMISE}, {HABIT}, {EVIDENCE}."


def problems(sentence):
    """What would break the brief: length, a second sentence, or the wrong order."""
    if not 1 <= len(sentence) <= LIMIT:
        yield f"{len(sentence)} characters, the limit is {LIMIT}"
    if not sentence.isprintable() or sentence != " ".join(sentence.split()):
        yield "it has to sit on one line without stray spaces"
    if re.findall(r"[.!?;]", sentence) != ["."] or not sentence.endswith("."):
        yield "it has to be exactly one sentence, closed by its only full stop"
    if not sentence.endswith("to make room."):
        yield "it has to stop while there is still a mug to put in"
    order = [sentence.find(part) for part in ("hot", "every morning", "yesterday's full mug", "microwave")]
    if -1 in order or order != sorted(order):
        yield "today's promise has to come before yesterday's full mug"
    if re.search(r"\b(lie|lying|because)\b", sentence):
        yield "the mug should say it, not an explanation"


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
