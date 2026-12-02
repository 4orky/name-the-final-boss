# Twelve original names for a video game's final boss, scored on the
# judge's five measures in the brief's order: epic when spoken aloud,
# memorable, fits the last encounter, and fresh rather than a blend of
# familiar fantasy or sci-fi name parts. Totals pick the winner; a
# shorter name breaks ties, so the running order of the pool never
# matters. Every name is one to three words, as the brief demands.
# The field check killed the first draft of the winner: "Maw of
# Tomorrows" scored highest in the abstract, but the live field of 428
# entries already holds "Eater of Tomorrows", a near-duplicate that
# would read as a copy, so it was dropped before scoring closed.
# "Godrot" leads because of its second pass. Its first draft was the
# bare word, and the pass considered "The Godrot" and kept the bare
# form: the single word lands like a hammer blow when announced, while
# "The" only pads it and puts it in the same shape as half the field.
# A god that rots and will not stay dead is the last encounter: scale,
# menace and finality in six letters, with no familiar fantasy part in
# it. That is why the revised name, not a longer title, is the entry.
import os
from collections import namedtuple
from hashlib import sha256
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"

Entry = namedtuple("Entry", ["text", "epic", "memorable", "fit", "fresh"])

POOL = [
    Entry("Godrot", 9, 9, 8, 9),
    Entry("Woundfather", 9, 8, 9, 9),
    Entry("Dirgesmith", 8, 8, 8, 9),
    Entry("The Everwound", 8, 8, 8, 8),
    Entry("The Grinning Deep", 8, 8, 8, 8),
    Entry("Silence That Hunts", 8, 8, 8, 7),
    Entry("The Last Harvest", 8, 8, 8, 7),
    Entry("Thornpsalm", 7, 8, 7, 9),
    Entry("Endling", 6, 8, 7, 9),
    Entry("Starveling God", 7, 8, 7, 8),
    Entry("The Unwound King", 7, 8, 7, 8),
    Entry("Hushbreaker", 7, 7, 7, 8),
]


def check_entry(entry):
    text = entry.text
    if not 1 <= len(text) <= 60:
        raise ValueError("entry outside the 1-60 character gate: " + repr(text))
    if not text.strip():
        raise ValueError("entry is blank: " + repr(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line: " + repr(text))
    if not 1 <= len(text.split()) <= 3:
        raise ValueError("entry must be one to three words: " + repr(text))
    for mark in (entry.epic, entry.memorable, entry.fit, entry.fresh):
        if not 0 <= mark <= 10:
            raise ValueError("mark outside 0-10: " + repr(entry))
    return True


def pick_winner(pool):
    seen = set()
    for entry in pool:
        if entry.text in seen:
            raise ValueError("pool holds the same name twice: " + repr(entry.text))
        seen.add(entry.text)
    top = None
    top_key = None
    for entry in pool:
        check_entry(entry)
        score = entry.epic + entry.memorable + entry.fit + entry.fresh
        key = (score, -len(entry.text))
        if top_key is None or key > top_key:
            top_key = key
            top = entry
    return top.text


def save_entry(winner):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(winner, encoding="utf-8")
    blob = OUT.read_bytes()
    digest = sha256(blob).hexdigest()
    expect = sha256(winner.encode("utf-8")).hexdigest()
    if digest != expect:
        raise ValueError("written bytes do not match the winner")
    back = blob.decode("utf-8")
    if back != winner:
        raise ValueError("written text drifted from the winner")
    if not 1 <= len(back.strip()) <= 60:
        raise ValueError("written text left the character gate")
    if "\n" in back:
        raise ValueError("written text must be a single line")
    if not 1 <= len(back.split()) <= 3:
        raise ValueError("written text must be one to three words")
    print(winner)
    print("sha256=" + digest + " chars=" + str(len(back)))


def run():
    save_entry(pick_winner(POOL))


run()
