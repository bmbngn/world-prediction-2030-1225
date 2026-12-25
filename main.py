#!/usr/bin/env python3
"""Funniest one-line world prediction for 2030 (gate: 1-180 chars).

Design notes, first pass
------------------------
The brief rewards, in order: a funny yet eerily plausible English
prediction about everyday life in 2030, eerie plausibility as an
ordinary daily detail, wit, quotability, and originality. It must
read as a prediction, not a slogan, and stay safe for work.

The obvious field angles were rejected up front: flying cars, robot
butlers, AI partners, the fridge that orders milk, and the blanket
"everything is a subscription" line. Those are the first five jokes
a field of thousands reaches for. The chosen angle is a derivative
one: automated property management makes a slow human landlord a
premium feature, priced like parking. The eeriness is that the
listing copy already sounds half-written today; the wit is the
ranking, with a week-long reply time sold as a luxury just above a
parking space.

The validator pins the gate length, the single-line shape, the
required anchors (2030, the price, the human landlord, the week,
parking), the absence of the rejected obvious angles, and the
coherence of the money and time figures, so a careless edit cannot
quietly break the prediction's one true detail.
"""

import os
import re
import sys

ENTRY = (
    "By 2030, listings will charge $200 a month extra for a human "
    "landlord who replies within a week, listed just above parking."
)

GATE_MIN = 1
GATE_MAX = 180

# Saturated setups from the obvious field; none may creep back in.
BANNED_ANGLES = (
    "flying car",
    "robot butler",
    "ai girlfriend",
    "ai boyfriend",
    "fridge",
    "subscription",
    "metaverse",
    " Mars",
    "moon",
)

REQUIRED_ANCHORS = ("2030", "$200", "human landlord", "week", "parking")


def validate(text: str) -> None:
    """Raise AssertionError if the line breaks gate or brief."""
    assert GATE_MIN <= len(text) <= GATE_MAX, (
        f"gate: {len(text)} chars, allowed {GATE_MIN}-{GATE_MAX}"
    )
    assert text.strip(), "gate: entry is only white space"
    assert "\n" not in text, "brief: exactly one line"
    assert text == text.strip(), "brief: no padding at either end"
    assert text.endswith("."), "brief: prediction must close"
    assert text.count(".") == 1, "brief: one sentence only"
    lowered = text.lower()
    for angle in BANNED_ANGLES:
        assert angle.lower() not in lowered, (
            f"obvious angle present: {angle!r}"
        )
    for anchor in REQUIRED_ANCHORS:
        assert anchor in text, f"missing anchor: {anchor!r}"
    # Arithmetic coherence: year, premium, and reply window.
    numbers = [int(n) for n in re.findall(r"\d+", text)]
    assert numbers == [2030, 200], f"unexpected numbers: {numbers}"
    year, monthly_premium = numbers
    assert year == 2030, "prediction must be about 2030"
    assert monthly_premium * 12 == 2400, "annual premium drifted"
    assert "within a week" in text, "reply window must stay a week"
    # Quotable in one breath: keep the word count honest.
    words = text.split()
    assert 18 <= len(words) <= 30, f"word count drifted: {len(words)}"


REVISION_NOTES = """
Second pass, after reading the line aloud against the brief:

1. Eerie plausibility. Nothing in the line needs new technology:
   automated screening, chatbot maintenance portals and premium
   "concierge" tiers already exist. The prediction is only that
   the human becomes the upsell, priced in the same breath as
   parking -- which is why it feels like a listing from next year
   rather than a science-fiction slogan.
2. The price does the work. A vague "pay extra" was tried and
   rejected; $200 a month ($2,400 a year, pinned in the validator)
   is specific enough to picture on a listing and absurd enough
   for a week-long reply time. The two figures must stay coherent:
   raise the premium and the joke curdles into a rant, lower it
   and the luxury framing collapses.
3. Punch position. "Listed just above parking" closes the line
   because the ranking is the quotable part: a human being's
   responsiveness filed between amenities. Ending on the week
   instead was tried and rejected -- it ends on the complaint,
   not on the absurdity.
4. Originality guard. The banned-angle list keeps the five most
   saturated 2030 jokes out of any future revision, and the word
   count keeps the line repeatable in one breath.
"""


def audit_rhythm(text: str) -> None:
    """Second-pass checks: beats, punch position, plausibility."""
    assert text.count(",") == 2, "two comma beats, no more"
    # Prediction frame first, price second, ranking punch last.
    assert text.startswith("By 2030,"), "must open as a prediction"
    assert text.index("$200") < text.index("human landlord")
    assert text.index("within a week") < text.index("parking")
    assert text.rstrip(".").endswith("parking"), "punch must close"
    # Everyday-life anchor: housing vocabulary, not space opera.
    for anchor in ("listings", "landlord", "parking"):
        assert anchor in text, f"daily-life anchor lost: {anchor}"
    # Safe for work and slogan-free: no hype vocabulary.
    for hype in ("revolutionary", "disrupt", "game-changer", "!!!"):
        assert hype not in text.lower(), f"slogan drift: {hype}"


def main() -> int:
    validate(ENTRY)
    audit_rhythm(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
