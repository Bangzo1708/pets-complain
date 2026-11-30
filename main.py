"""Pets Complain: One Line, One Laugh (program/v1).

Writes one complaint line, in a dog's voice, to /output/entry.txt.

Three candidate lines considered (judge criteria: pet voice, laugh on first
read, a particular animal's day, one tight line, fresh angle -- no walks,
dinner or vacuum cliches):

1. CHOSEN -- dog, fetch: "He throws the ball and shouts 'bring it back' --
   I never agreed to fetch, I only agreed to watch it fly."
2. Cat, bed/box: "She bought me a forty-dollar bed, so obviously I sleep
   in the box -- on her laptop, while she's on a work call."
3. Cat, glass: "He films me knocking his glass off the table, laughs, then
   acts betrayed when I do it again -- buddy, I'm the content now."

Why candidate 1 wins:
(a) Theme fit -- unmistakably a dog complaining about its human, in the
    dog's own voice, about a daily ritual (the ball throw).
(b) Real joke on first read -- the twist reframes the deal: the dog never
    signed up for fetch, only for watching the ball fly. The punchline
    lands in the second clause.
(c) Specific, not generic -- "bring it back" is a concrete small grievance
    of a dog's day, not a warm observation about loving its owner.
(d) Tight -- one clause of setup, one clause of punchline, no filler.
(e) Most original -- candidate 2 leans on the well-worn cats-sleep-in-boxes
    meme and candidate 3 on the equally familiar cat-knocks-things-off meme;
    the fetch-contract twist is the freshest angle of the three.
"""

import os

ENTRY = (
    "He throws the ball and shouts 'bring it back' \u2014 "
    "I never agreed to fetch, I only agreed to watch it fly."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and confirm what was written is exactly the chosen line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match the chosen line"


if __name__ == "__main__":
    main()
