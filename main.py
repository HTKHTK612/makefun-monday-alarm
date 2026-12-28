"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Bounty page:
https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0

The joke has to fit on one line and stay within 160 characters.
This little program checks those two rules, then saves the line
where the judges expect to find it.
"""

from pathlib import Path

# The excuse itself: Monday takes the blame so the alarm can keep its job.
LINE = (
    "My alarm didn't fail me; Monday negotiated a hostage exchange "
    "and traded my 7 a.m. for one more dream."
)
MAX_CHARS = 160


def validate(line: str) -> None:
    """Reject anything that breaks the one-line, 160-character rule."""
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is over {MAX_CHARS} characters")


def write_entry(line: str) -> Path:
    """Save the line, preferring /output and falling back locally."""
    payload = line + "\n"
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        preferred.write_text(payload, encoding="utf-8")
        return preferred
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(payload, encoding="utf-8")
        return fallback


def main() -> None:
    validate(LINE)
    destination = write_entry(LINE)
    print(f"Wrote {len(LINE)} characters to {destination}")


if __name__ == "__main__":
    main()
