#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes: the entry, written to entry.txt.

Entry for make.fun's "Planet Earth v2.0 Patch Notes" bounty. The program
holds a small workshop of candidate patch notes, scores each against the
judge's brief in the brief's own order (reads as a genuine patch note for
Planet Earth v2.0 naming a change, fix, regression or known issue; earns a
real laugh through a specific surprise; has a sharp idea underneath it,
recasting something true and mildly annoying as a software change; keeps a
straight engineer's face, sounding like a changelog rather than stand-up;
lands in one line, spending its words on the turn), and writes the best
one to $MAKEFUN_OUTPUT_DIR/entry.txt, exactly as the competition's
program/v1 harness expects.

All six candidates below are fresh drafts written for this bounty. None
copies any earlier entry of ours (the one-star review of the planet used
a review register, not a changelog register, and shared no wording).
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order, character count as hand-checked and asserted below).
CANDIDATES = [
    (
        "Known issue: gravity still ships with no off switch; closed as "
        "'working as intended' after 4.5 billion years of complaints.",
        "best: the purest changelog register of the set, a 'known issue' "
        "with a ticket closed as 'working as intended' is exactly the dry "
        "editor's humour, and the 4.5-billion-year wait is the specific "
        "surprise that lands the laugh without explaining itself",
        (10, 10, 9, 10, 10),
        123,
    ),
    (
        "Fixed: Daylight Saving Time now actually saves daylight; the hour "
        "stolen every spring has been returned, with interest.",
        "strong: recasts a genuinely annoying real-world ritual as a "
        "software fix, and 'with interest' is a sharp final turn, but "
        "the setup spends slightly more of the line than the winner",
        (10, 9, 10, 10, 9),
        119,
    ),
    (
        "Nerfed: mosquitoes. Bite damage reduced 40%, and they must now "
        "file a written request 24 hours before feeding.",
        "strong: the biggest single laugh of the set, and 'Nerfed' is "
        "perfect changelog voice, but the complaint is a familiar one "
        "and the idea underneath is thinner than the winner's",
        (10, 10, 8, 10, 9),
        110,
    ),
    (
        "Fixed: the Moon was drifting away at 3.8 cm per year; it has "
        "been asked to stay, and the tides have been tightened as a "
        "precaution.",
        "good: a true, specific fact recast as a fix, very dry, but the "
        "laugh is softer than the winner's and the line spends words on "
        "two clauses where one turn would do",
        (10, 8, 10, 10, 8),
        131,
    ),
    (
        "Fixed: the Sun no longer sets in the middle of video calls; it "
        "was a scheduling conflict, not a personal attack.",
        "good: relatable and straight-faced, but the video-call frame "
        "leans stand-up rather than changelog, and the joke is broader "
        "than the winner's",
        (9, 9, 8, 8, 10),
        112,
    ),
    (
        "Fixed: rain now respects gravity in all regions; the upside-down "
        "rain reported in Australia was a feature request, not a bug.",
        "good: the 'feature request, not a bug' turn is dry and "
        "changelog-true, but the premise is a stretch and the laugh is "
        "smaller than the winner's",
        (10, 8, 7, 10, 9),
        125,
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# Length gate from the competition harness: /output/entry.txt must be
# UTF-8 text of MIN_LENGTH to MAX_LENGTH characters, not only white
# space, a single line.
MIN_LENGTH = 1
MAX_LENGTH = 180
assert MIN_LENGTH <= len(LINE) <= MAX_LENGTH, f"line is {len(LINE)} characters"
def validate(line, expected_length):
    """Check the winning line against the entry gate before writing it.

    The line must be a single non-empty line whose length sits inside
    the MIN_LENGTH..MAX_LENGTH gate and matches the hand-counted length
    recorded for the candidate, so a silent edit to the winning text
    can never slip through to entry.txt.
    """
    assert MIN_LENGTH <= len(line) <= MAX_LENGTH, (
        f"line is {len(line)} characters"
    )
    assert len(line) == expected_length, (
        "hand-counted length disagrees with len(line)"
    )
    assert "\n" not in line and line.strip() == line, (
        "line must be a single non-empty line with no surrounding whitespace"
    )


validate(LINE, BEST[3])


def main() -> None:
    # validate() already ran at import time, so by the time we write the
    # file we know the line is a single non-empty line inside the length
    # gate; the write itself never re-checks, it only persists the
    # validated text byte-for-byte.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
