"""Your Houseplant Writes Your Performance Review.

Writes the houseplant's one-line review to /output/entry.txt (falling back to
a local output/ directory when /output is not writable, e.g. in development).
"""

import os

# The review: praise for neglect, the last drink, the eviction for a router,
# and the rating that lands the joke.
LINE = "Annual review: exceeds expectations at neglect — last drink was your housewarming, evicted from the window for a router, still calls me 'low maintenance.' Rating: needs improvement."
MAX_CHARS = 200


def validate(line: str) -> None:
    """Gate checks: 1-200 characters, exactly one line."""
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line
    assert line == line.strip() and line.strip(), "no padding, not blank"


def write_entry(line: str) -> str:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
