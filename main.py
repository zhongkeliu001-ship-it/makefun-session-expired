"""Entry for 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes a single line -- the expired-session notice, rewritten as a
nightclub bouncer coldly barring you at the door -- to /output/entry.txt.
"""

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
