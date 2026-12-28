"""Entry program for a one-line Monday morning excuse.

Competition: Monday Ate My Alarm: Your Funniest One-Line Excuse
Bounty page:
https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0

The whole job here is deliberately small. When this file runs, it
checks that the chosen excuse is still a single line within the
160 character ceiling, then stores that line as UTF-8 text with
exactly one trailing newline. The preferred destination is
/output/entry.txt; if that location cannot be written, the program
falls back to a local output/entry.txt instead.
"""

from pathlib import Path

# The chosen excuse runs to 102 characters, comfortably
# inside the 160 character limit for this bounty.
LINE = (
    "My alarm didn't fail me; Monday negotiated a hostage exchange "
    "and traded my 7 a.m. for one more dream."
)

CHARACTER_LIMIT = 160
PREFERRED_PATH = Path("/output/entry.txt")
FALLBACK_PATH = Path("output/entry.txt")


def validate(line):
    """Reject anything that would break the one-line format."""
    if not line.strip():
        raise ValueError("the entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be exactly one line")
    if len(line) > CHARACTER_LIMIT:
        raise ValueError(
            f"the entry has {len(line)} characters, "
            f"over the {CHARACTER_LIMIT} character limit"
        )
    return line


def write_entry(line):
    """Write the line, preferring /output and falling back locally."""
    last_error = None
    for destination in (PREFERRED_PATH, FALLBACK_PATH):
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(line + "\n", encoding="utf-8")
            return destination
        except OSError as error:
            last_error = error
    raise OSError("neither output location could be written") from last_error


def main():
    line = validate(LINE)
    destination = write_entry(line)
    print(f"Wrote {len(line)} characters to {destination}")


if __name__ == "__main__":
    main()
