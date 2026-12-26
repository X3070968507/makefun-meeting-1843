"""Write one funny one-line excuse for dozing off in a meeting.

The entry is the excuse a worker blurts out the moment they wake up:
their eyelids, not they, were off holding a meeting of their own.
"""

import os

EXCUSE = (
    "Sorry, I wasn't sleeping — my eyelids were just holding an "
    "emergency meeting about why we're still in this one."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
