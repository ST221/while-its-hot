"""One sentence: the small lie told in a parked car outside work every morning.

One song is the excuse and the next song is the truth. The speaker is the one who lets
it start, so nothing has to be confessed; the line stops there, with the engine off and
nobody at their desk yet.
"""

import os
import sys
from pathlib import Path

LIMIT = 240

PARKED = "Every morning I sit in the car outside work"
LIE = "and tell myself I'm only waiting for this song to finish"
NEXT = "and then I let the next one start"
SENTENCE = f"{PARKED} {LIE}, {NEXT}."


def problems(sentence):
    """What would break the brief, or the order the line depends on."""
    if not 1 <= len(sentence) <= LIMIT:
        yield f"{len(sentence)} characters, the limit is {LIMIT}"
    if not sentence.isprintable() or sentence != " ".join(sentence.split()):
        yield "it has to sit on one line without stray spaces"
    if [c for c in sentence if c in ".!?;:"] != ["."] or not sentence.endswith("."):
        yield "it has to be exactly one sentence, closed by its only full stop"
    if not sentence.startswith("Every morning "):
        yield "one long song is a mood, every morning is a lie: it opens on every morning"
    steps = [sentence.find(part) for part in ("in the car", "tell myself", "this song", "I let")]
    if -1 in steps or steps != sorted(steps):
        yield "the car, the lie, this song, then the speaker's own doing: in that order"
    if not sentence.endswith("I let the next one start."):
        yield "it has to stop when the next song starts, with no reason given"
    if "\u2013" in sentence or "\u2014" in sentence:
        yield "somebody talking in a car does not use dashes"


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
