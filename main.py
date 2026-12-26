"""Write one funny one-line excuse for dozing off in a meeting.

The entry is the excuse a worker blurts out the moment they wake up:
their eyelids, not they, were off holding a meeting of their own.
"""

import os

EXCUSE = (
    "Sorry, I wasn't asleep — my eyelids called an emergency "
    "meeting to discuss why we're still in this one."
)


def check(line: str) -> str:
    """Enforce the gate: one line of 1 to 160 characters, not blank."""
    line = line.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    # An empty variable counts as unset; the grader mounts /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check(EXCUSE) + "\n")
    # The grader reads /output as a different user, so keep it readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
