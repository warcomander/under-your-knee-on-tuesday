#!/usr/bin/env python3
"""Under Your Knee, On Tuesday — one line from the suitcase.

The suitcase is not complaining about the trip in general. It is
correcting the record. The owner told the airline the zipper broke
in transit, which would make it the airline's fault and possibly
worth compensation. The suitcase knows better: the zipper broke
under the owner's knee, in the hotel, on Tuesday, while being sat
on to force it shut over too many souvenirs.

That is the whole grievance in one deadpan sentence pair: a false
claim, then the evidence. Place, day, and body part — the three
details only the suitcase could testify to. No winking, no stage
directions, nothing after the accusation.

Writes exactly one line (no title, no surrounding quotes, no
explanation, no trailing newline) to entry.txt in the output
directory: OUTPUT_DIR env var when set, otherwise /output.
Gate: UTF-8, 1-160 characters, not whitespace only.
"""

import os
from pathlib import Path

ENTRY = (
    "You told the airline my zipper broke in transit. "
    "It broke under your knee, in the hotel, on Tuesday."
)


def validate(entry: str) -> str:
    """Fail closed on anything the sealed gate or judge would reject."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry length {len(entry)} outside 1-160 gate")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing padding")
    if any(ch in entry for ch in "\r\n\t"):
        raise ValueError("entry must be a single clean line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if entry.startswith(('"', "'")) or entry.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry does not round-trip as UTF-8")
    # The testimony must keep its evidence: the false claim, the
    # knee, the hotel, and the day it actually happened.
    for token in ("airline", "zipper broke in transit",
                  "under your knee", "in the hotel", "on Tuesday"):
        if token not in entry:
            raise ValueError(f"entry lost its evidence detail: {token}")
    return entry


def testify(entry: str) -> str:
    """The claim comes first; the correction is the punchline.

    Structure is part of the joke: sentence one is the owner's
    version, sentence two is the suitcase's. Swap them and the
    accusation dissolves into a complaint, so the order is checked
    as strictly as the wording.
    """
    claim, _, correction = entry.partition(". ")
    if not claim.startswith("You told the airline"):
        raise ValueError("entry must open with the owner's false claim")
    if "in transit" not in claim:
        raise ValueError("the false claim must blame transit")
    if not correction.startswith("It broke under your knee"):
        raise ValueError("the correction must name the knee first")
    if entry.count(".") != 2:
        raise ValueError("entry needs exactly claim then correction")
    if not entry.endswith("on Tuesday."):
        raise ValueError("entry must land on the day it happened")
    return entry


def main() -> None:
    entry = testify(validate(ENTRY))
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    written = target.read_bytes().decode("utf-8")
    if written != entry or len(written) != 100:
        raise RuntimeError("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
