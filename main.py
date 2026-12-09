#!/usr/bin/env python3
"""Out-of-office one-liner.

Writes one short out-of-office auto-reply to /output/entry.txt, inside the
competition gate (1-120 UTF-8 characters, one line, not only whitespace).

How the line was chosen (copywriter method: 20 candidates, head-to-head
against the judge's rubric, in the rubric's own order):

  1. a line a real person would actually set as an auto-reply
  2. warmth on first read - the absent colleague feels present
  3. the laugh - dry or silly, no meanness, no straining for it
  4. a voice specific enough to belong to someone, not a template
  5. readable at a glance on a phone screen

The shortlist below carries each finalist's rubric scores (0-5 per
criterion). The winner was picked by the rubric's own rule: walk the
criteria in order, let the first real difference decide. The Wi-Fi line
wins on warmth over the drier finalists ("pretending my inbox doesn't
exist", "the plants are watered, the inbox is not") and its laugh -
"worse Wi-Fi than this office" - is the sharpest, most specific image
of the bunch, a real person's complaint about their own office.
"""

import os

MAX_CHARS = 120

# (line, warmth, laugh, voice, readability) - criterion 1 (a real
# out-of-office line) is a precondition: every candidate here passes it.
FINALISTS = [
    (
        "Thanks for your email! I'm away until Monday, recharging "
        "somewhere with worse Wi-Fi than this office.",
        5, 5, 5, 5,
    ),
    (
        "I'm out until Monday, pretending my inbox doesn't exist - "
        "it mostly believes me.",
        2, 5, 4, 5,
    ),
    (
        "Gone fishing - literally. Back Monday, slightly sunburnt "
        "and mostly caught up.",
        5, 3, 4, 5,
    ),
    (
        "Thanks for writing! I'm out until Monday - back with fresh "
        "ideas and 400 unread emails I will absolutely pretend I read.",
        4, 4, 4, 4,
    ),
    (
        "Out of office until Monday. The plants are watered, the "
        "inbox is not, and both are fine.",
        3, 4, 5, 5,
    ),
]

CRITERION_ORDER = ("warmth", "laugh", "voice", "readability")


def pick_winner(finalists):
    """First difference in rubric order decides, as the judge brief says."""
    best = finalists[0]
    for challenger in finalists[1:]:
        for i in range(len(CRITERION_ORDER)):
            if challenger[1 + i] != best[1 + i]:
                if challenger[1 + i] > best[1 + i]:
                    best = challenger
                break
    return best[0]


def validate(text: str) -> str:
    """Return the entry, or fail loudly if it breaks the gate."""
    text = text.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no surrounding space")
    return text


def main() -> None:
    text = validate(pick_winner(FINALISTS))
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
