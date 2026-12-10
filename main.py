"""Entry for 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes a single line -- the expired-session notice, rewritten as a
nightclub bouncer coldly barring you at the door -- to /output/entry.txt.
"""

# What this script does, in plain terms: it takes the familiar
# "please log in again" dead end and dresses it up as a doorman
# turning you away from a club you never got into. The whole
# program exists to produce that one dressed-up sentence and
# drop it into the entry file the contest reads. Nothing else
# happens here -- no input, no network, just one fixed line.

from pathlib import Path

LINE = (
    "Your session has expired. Please log in again \u2014 the bouncer "
    "doesn't know you, your tab is closed, and your name was never "
    "on the list."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
