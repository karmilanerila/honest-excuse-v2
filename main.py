"""The Honest Excuse — one line for the boss.

Writes a single excuse for a missed deadline: honest slightly past
the point of safety, specific enough to be recognisable from any
working week, and still funny rather than a complaint.
"""

import os

# The easy part got done on Monday. The last slide has been in
# negotiations ever since, and the negotiations are not going well.
EXCUSE = (
    "I did the easy 90% on Monday and have been emotionally "
    "negotiating with the last slide since. It is winning."
)


def output_path():
    """Where the grader expects the entry text."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def checked_line():
    """Return the excuse, refusing anything outside the gate."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 280:
        raise ValueError("excuse must be 1-280 characters")
    if "\n" in line or not line.strip():
        raise ValueError("excuse must be one non-empty line")
    return line


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = (checked_line() + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
