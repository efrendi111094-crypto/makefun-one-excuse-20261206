#!/usr/bin/env python3
"""One funny sentence excusing a game studio's latest delay.

The excuse is believable because it names a specific, visual bug any
player of a big open-world game has seen: the horse you ride in the
trailer kept falling through the map. The punch is the turn on the
last clause — "and frankly, so did our release date" — where the
falling horse becomes the falling schedule, so the delay is no longer
an apology but a confession that the game and the date share the same
physics bug. It works in a single breath, names the biggest game
without naming it, and lands hardest on the final five words, which
is exactly what a one-line excuse needs.
"""

LINE = (
    "We delayed the game again because the horse you ride in the trailer "
    "kept falling through the map, and frankly, so did our release date."
)
CHAR_LIMIT = 200
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the character cap.

    The gate reads the file as written, so the length check runs on the
    final text itself (no trailing newline is written) and any stray
    newline inside the line is collapsed away by the split-join instead
    of slipping through as a second line.
    """
    squashed = " ".join(text.split())
    if not squashed:
        raise ValueError("line must not be empty")
    if len(squashed) > CHAR_LIMIT:
        raise ValueError(f"line is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    return squashed


def validate(line: str) -> dict:
    """Check the gate's rules on the final line and report its shape.

    The gate requires 1 to 200 characters of UTF-8 text, not only white
    space, and the bounty is one funny sentence excusing a delay, so
    the line must name the delay, give the excuse, and stay a single
    line. The counts below are computed from the line itself, so the
    report can never drift from the artifact.
    """
    stats = {
        "chars": len(line),
        "words": len(line.split()),
        "sentences": line.count("."),
    }
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if stats["chars"] > CHAR_LIMIT:
        raise ValueError(f"line is {stats['chars']} chars, over the {CHAR_LIMIT} cap")
    if "delayed" not in line:
        raise ValueError("line must name the delay")
    if "horse" not in line:
        raise ValueError("line must carry its concrete excuse (the horse)")
    if stats["sentences"] != 1:
        raise ValueError("line must be exactly one sentence")
    return stats


def run() -> int:
    line = one_line(LINE)
    stats = validate(line)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(line)
    print(f"{line} ({stats['chars']} chars, {stats['words']} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
