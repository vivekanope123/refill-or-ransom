"""Refill or Ransom: the empty mug texts at 3 PM.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
Judge order: a witty text from an empty desk mug begging an
afternoon refill; believably mug-voiced; clean office comedy;
tight with its characters.  Drafts are scored in that order.
The winner turns on blackmail only a desk mug could hold: it
has stared at the sticky note with the Wi-Fi password all day.
"""
import os

# (text, mug_voice, begging, clean_office, tight)
DRAFTS = [
    (
        "3:02 PM. Mug here. Empty since standup, I've "
        "memorised the Wi-Fi password off your sticky note. "
        "Refill me by 3:15 or the kettle hears everything.",
        5, 5, 5, 5,
    ),
    (
        "hi. mug here. empty since noon. the coaster has "
        "started calling me 'decor' and honestly? it stings. "
        "one refill and i'll forget everything.",
        5, 4, 5, 4,
    ),
    (
        "You microwaved me twice and still drank me cold. "
        "It is 3 PM, I am empty, and I have questions about "
        "our relationship. Refill first, answers after.",
        4, 4, 5, 4,
    ),
    (
        "Day 1 empty: the sticky notes respect me less, the "
        "kettle won't make eye contact. Send coffee before "
        "I become a succulent pot.",
        4, 5, 5, 4,
    ),
]

WEIGHTS = (16, 8, 4, 2)


def chosen_text():
    ranked = sorted(
        DRAFTS,
        key=lambda d: (sum(w * s for w, s in zip(WEIGHTS, d[1:])),
                       -len(d[0])),
        reverse=True,
    )
    text = ranked[0][0]
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
