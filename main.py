#!/usr/bin/env python3
"""One museum wall card from the year 3026.

A 2026 household object, explained deadpan to future archaeologists in
a single sentence, written to /output/entry.txt. Fifteen drafts were
written by hand and marked against the brief in the order the brief
gives its weights: does it read as a real wall card, is the wit
unannounced, are the details concrete, does the voice stay flat and
official, and is there no padding. Highest total wins; the shorter
draft wins a tie. The same input always produces the same file.
"""

import hashlib
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Draft:
    """A hand-written candidate with its five brief marks."""

    text: str
    fit: int
    wit: int
    detail: int
    tone: int
    brevity: int

    @property
    def total(self):
        """The five marks added up, each out of ten."""
        return self.fit + self.wit + self.detail + self.tone + self.brevity


MIN_CHARS = 1
MAX_CHARS = 280
OUT_PATH = "/output/entry.txt"

# Fifteen drafts, each with its marks in brief order (fit, wit,
# detail, tone, brevity). The object search skipped the crowded
# field -- remote control, rice cooker, robot vacuum, drip coffee
# machine, junk drawer, reusable grocery bag -- and went looking in
# quieter corners of the 2026 kitchen and bathroom instead.
# Winner: the second draft, 49 of 50 -- the cling film card.
DRAFTS = [
    # First version of the winner; the ending explains itself one clause too far.
    Draft(
        text=(
            "Cling film, c. 2026: a transparent "
            "roll that sealed leftovers, and, when "
            "pulled from its box, adhered to "
            "itself, to the worktop and to the "
            "hands of its user, but never to the "
            "bowl it was meant to cover."
        ),
        fit=10,
        wit=10,
        detail=10,
        tone=10,
        brevity=8,
    ),
    # The winner: material named, punch cut to the bone.
    Draft(
        text=(
            "Cling film, c. 2026: a transparent "
            "plastic roll that sealed leftovers, "
            "and, when pulled from its box, "
            "adhered to itself, to the counter "
            "and to the hands of its user, but "
            "never, in recorded use, to the bowl."
        ),
        fit=10,
        wit=10,
        detail=10,
        tone=10,
        brevity=9,
    ),
    # Strong obsolescence joke, but one fact, not a scene.
    Draft(
        text=(
            "Phone charging cable, 2026: a white "
            "cord, frayed at both ends within a "
            "year, that carried power from the "
            "wall to the telephone and was "
            "replaced more often than the "
            "telephone it served."
        ),
        fit=10,
        wit=9,
        detail=9,
        tone=10,
        brevity=10,
    ),
    # True household habit; the joke is a touch gentler.
    Draft(
        text=(
            "Electric kettle, 2026: a jug that "
            "boiled water in ninety seconds and "
            "announced completion by switching "
            "itself off with a click, after "
            "which its owner poured the water "
            "and immediately boiled the kettle "
            "again."
        ),
        fit=10,
        wit=9,
        detail=10,
        tone=10,
        brevity=9,
    ),
    # Lovely barefoot detail; the wit is a murmur.
    Draft(
        text=(
            "Clothes peg, c. 2026: two pieces of "
            "wood joined by a spring, pinched "
            "open by hand to hold wet laundry "
            "to a line, the cheapest fastener "
            "in the house and the one most "
            "often stepped on barefoot."
        ),
        fit=10,
        wit=8,
        detail=10,
        tone=10,
        brevity=9,
    ),
    # Strong deadpan; the close is a little clinical.
    Draft(
        text=(
            "Toilet plunger, c. 2026: a wooden "
            "handle ending in a rubber cup, "
            "kept behind the toilet in every "
            "home and discussed in none, used "
            "to restore by suction what "
            "flushing had failed to remove."
        ),
        fit=10,
        wit=9,
        detail=9,
        tone=10,
        brevity=9,
    ),
    # Specific list, but the triple is a shade too neat.
    Draft(
        text=(
            "Fridge magnet, c. 2026: a small "
            "coloured weight that held "
            "children's drawings, takeaway "
            "menus and unpaid bills to the "
            "refrigerator door, the household's "
            "noticeboard, filing cabinet and "
            "gallery in one."
        ),
        fit=10,
        wit=8,
        detail=10,
        tone=10,
        brevity=9,
    ),
    # Good closing image; "mourned never" winks slightly.
    Draft(
        text=(
            "Dish sponge, c. 2026: a yellow foam "
            "rectangle, replaced monthly and "
            "mourned never, which cleaned the "
            "plates and then, having absorbed "
            "everything it touched, was "
            "discarded for smelling of the work "
            "it had done."
        ),
        fit=10,
        wit=9,
        detail=9,
        tone=9,
        brevity=8,
    ),
    # Dry and true; the setup takes a fraction longer.
    Draft(
        text=(
            "Dustpan, c. 2026: a shallow tray "
            "with a short brush, used to gather "
            "crumbs into a pile and then, with "
            "great care, into the tray, from "
            "which half of them fell back onto "
            "the floor."
        ),
        fit=10,
        wit=9,
        detail=9,
        tone=10,
        brevity=9,
    ),
    # Real household truth; the decade figure is invented.
    Draft(
        text=(
            "Can opener, 2026: a hand-cranked "
            "wheel that cut the lids from tins, "
            "a tool every household owned, none "
            "could find, and all replaced, on "
            "average, once a decade."
        ),
        fit=10,
        wit=8,
        detail=9,
        tone=10,
        brevity=10,
    ),
    # Competent, but describes without a turn.
    Draft(
        text=(
            "Lint roller, 2026: a cardboard tube "
            "wound with adhesive sheets, each "
            "peeled away after a single use, by "
            "which a household removed the hair "
            "of its pets from the clothes it "
            "wore to leave the house."
        ),
        fit=10,
        wit=7,
        detail=9,
        tone=10,
        brevity=9,
    ),
    # Real contradiction, but points at its own irony.
    Draft(
        text=(
            "Air fryer, c. 2026: a countertop box "
            "that cooked food with hot air "
            "alone and was nevertheless called "
            "a fryer, its owners describing "
            "everything it produced, without "
            "exception, as crispy."
        ),
        fit=10,
        wit=8,
        detail=9,
        tone=9,
        brevity=9,
    ),
    # Nicely curatorial; the object is slight for a wall.
    Draft(
        text=(
            "Hair tie, c. 2026: an elastic loop "
            "worn on the wrist until needed, "
            "used to gather hair and lost at "
            "the rate of one a week, a household "
            "expense no budget ever recorded."
        ),
        fit=10,
        wit=8,
        detail=9,
        tone=10,
        brevity=9,
    ),
    # Slightly editorial; the cold cling is the best image.
    Draft(
        text=(
            "Shower curtain, 2026: a plastic "
            "sheet hung on rings inside the "
            "bath, whose stated purpose was to "
            "keep the water in and whose actual "
            "effect was to billow inward and "
            "cling, cold, to the bather."
        ),
        fit=10,
        wit=8,
        detail=9,
        tone=9,
        brevity=9,
    ),
    # Exact, but gestures at a joke without landing one.
    Draft(
        text=(
            "Potato peeler, c. 2026: a handled "
            "blade that removed the skins of "
            "potatoes in long ribbons, a task "
            "its owners performed standing at "
            "the sink, every time, as if it "
            "were the first."
        ),
        fit=10,
        wit=7,
        detail=9,
        tone=10,
        brevity=9,
    ),
]  # fifteen drafts; the second one wins with 49 of 50.


def choose_entry(drafts):
    """Pick the highest total; a tie goes to the shorter draft."""
    winner = None
    for draft in drafts:
        marks = (draft.fit, draft.wit, draft.detail, draft.tone, draft.brevity)
        for mark in marks:
            if not 0 <= mark <= 10:
                raise ValueError(f"mark outside 0-10: {draft.text!r}")
        if not draft.text.strip():
            raise ValueError("a draft is blank")
        if not MIN_CHARS <= len(draft.text) <= MAX_CHARS:
            raise ValueError(f"draft outside the gate: {len(draft.text)} chars")
        rank = (draft.total, -len(draft.text))
        if winner is None or rank > winner[0]:
            winner = (rank, draft)
    return winner[1]


def write_entry(chosen):
    """Write the winning sentence and check what landed on disk."""
    digest = hashlib.sha256(chosen.encode("utf-8")).hexdigest()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(chosen)
    with open(OUT_PATH, "rb") as handle:
        stored = handle.read()
    if hashlib.sha256(stored).hexdigest() != digest:
        raise ValueError("entry.txt failed its SHA-256 check after writing")
    text = stored.decode("utf-8")
    if stored != chosen.encode("utf-8"):
        raise ValueError("entry.txt bytes are not the chosen sentence")
    if stored.endswith(b"\n"):
        raise ValueError("the entry must not end with a newline")
    if text != chosen:
        raise ValueError("entry.txt is not the sentence that was chosen")
    if "\n" in text:
        raise ValueError("the entry must stay on one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry outside the gate: {len(text)} chars")
    return text, digest


def build_entry():
    """Select the winner, write it, and report the result."""
    chosen = choose_entry(DRAFTS)
    text, digest = write_entry(chosen.text)
    print(f"wrote {len(text)} chars to {OUT_PATH} (sha256 {digest[:12]})")
    print(text)


def _launch():
    build_entry()


_launch()
