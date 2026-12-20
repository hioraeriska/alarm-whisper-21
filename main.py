"""One-line alarm clock review entry.

The clock adapted: after hundreds of snoozes it stopped screaming
and switched to a whisper that actually works. Running this module
writes that review to entry.txt in the output directory (/output
when the grader provides it, otherwise the current directory).
The line is checked against the 140-character gate before writing.
"""

import os
import sys

REVIEW = (
    "★★★★☆ Docked one star: after 214 snoozes it quit screaming "
    "at 6:30 and started whispering 'your mother knows.' "
    "That worked better."
)
MAX_CHARS = 140


def output_path() -> str:
    directory = "/output" if os.path.isdir("/output") else "."
    return os.path.join(directory, "entry.txt")


def main() -> int:
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        print(f"review length {len(REVIEW)} outside gate", file=sys.stderr)
        return 1
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
