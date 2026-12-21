"""Write one line calling AI stocks versus Bitcoin, one year out.

The line commits in its first word: Bitcoin wins, because AI stocks
must re-earn a rich multiple every quarter while a fixed supply never
has to report earnings. It is written to entry.txt inside
MAKEFUN_OUTPUT_DIR, or /output when that variable is not set.
"""

import os
from pathlib import Path

# Six candidates were compared pairwise; this line won on conviction:
# side named first, two exact numbers (30x, 21 million), no hedge.
CALL = (
    "Bitcoin wins the next 12 months: AI stocks must earn their 30x "
    "multiples every quarter, while 21 million coins never miss guidance."
)

ENTRY_FILENAME = "entry.txt"


def output_directory():
    """Return where entry.txt belongs: MAKEFUN_OUTPUT_DIR or /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry(directory):
    """Create the output directory if needed and write the call."""
    directory.mkdir(parents=True, exist_ok=True)
    entry_path = directory / ENTRY_FILENAME
    entry_path.write_text(CALL + "\n", encoding="utf-8")
    return entry_path


def check_line(line):
    """Guard the contest limit: one line, at most 180 characters."""
    assert "\n" not in line
    assert 1 <= len(line) <= 180, len(line)
    return line


def main():
    check_line(CALL)
    write_entry(output_directory())


if __name__ == "__main__":
    main()
