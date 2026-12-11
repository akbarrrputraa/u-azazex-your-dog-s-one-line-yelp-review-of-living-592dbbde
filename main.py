"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review (<=199 characters) from the dog's
point of view to /output/entry.txt, as the competition gate requires.
Deterministic: the same line on every run, no network, no randomness.
"""

import os

# Revised for specificity: the exact 20-minute dinner delay and the
# nightly dryer-warmed blanket pin this to one household, while the
# fridge rehearsals land the joke in the first clause.
REVIEW = (
    "★★★★☆ He rehearses phone calls to the fridge, apologizes to "
    "chairs he bumps, and serves my dinner 20 minutes late — yet "
    "nightly he warms my blanket in the dryer. Would renew lease."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    assert REVIEW.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
