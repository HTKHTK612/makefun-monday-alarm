"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Entry for the make.fun bounty:
https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0

Writes exactly one funny excuse line (160 characters or fewer) to
/output/entry.txt as UTF-8, single line, single trailing newline.
Falls back to local output/entry.txt when /output is not writable.
"""

import os

# The confirmed entry line: 102 characters, within the 160-character limit.
LINE = "My alarm didn't fail me; Monday negotiated a hostage exchange and traded my 7 a.m. for one more dream."

MAX_CHARACTERS = 160


def validate(line: str) -> None:
    """Ensure the entry is a single line within the character limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(
            f"Entry must be 1-{MAX_CHARACTERS} characters, got {len(line)}"
        )


def write_entry(line: str) -> str:
    """Write the entry to /output/entry.txt, falling back to ./output/."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("Could not write entry.txt to /output or ./output")


def main() -> None:
    validate(LINE)
    path = write_entry(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
