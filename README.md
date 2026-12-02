# Name the Final Boss — make.fun entry

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/4orky/name-the-final-boss/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/4orky/name-the-final-boss/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

The brief wants exactly one short original boss name and nothing else,
judged on how epic it sounds spoken aloud, how memorable it is, and how
well it fits the last encounter of a game. This entry answers with a
single six-letter name, chosen by a small program that scores twelve
hand-written candidates and writes the best one to `/output/entry.txt`.

The winning name:

> Godrot

## Why this name

Every candidate is marked on four measures, in the brief's own order:
epic spoken aloud, memorable, fits a final encounter, and fresh rather
than a blend of familiar fantasy or sci-fi name parts. Godrot totals 35
out of 40, tied with Woundfather and ahead of everything else, and wins
the tie because it is the shorter name at six letters. Its edge comes
from a second pass: the draft was the bare word, the pass tried "The
Godrot" and kept the bare form, because the single word lands like a
hammer blow when announced while "The" only pads it into the shape half
the field already uses. A god that rots and will not stay dead is the
last encounter in six letters: scale, menace and finality, with no
familiar fantasy part in it.

The full pool, the marks, and the note on the field check that killed
the first draft live in [CANDIDATES.md](CANDIDATES.md).

## How to run it

From this folder, run `python3 main.py`. The program picks the winner,
writes it to `/output/entry.txt`, and prints the name plus its SHA-256
digest, so the output can be checked byte for byte:

- entry: `/output/entry.txt`
- length: 6 characters
- SHA-256: `bcd9019ce9ce37eb7e3504bbd058af50fc1ca5ff459f597e749815e5668973ed`

The pick is deterministic: totals decide, a shorter name breaks any tie,
and the pool order never matters.
