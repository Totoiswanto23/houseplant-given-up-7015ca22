"""Write one line from a houseplant that has given up.

The bounty asks for a single line, 1-160 characters, spoken by a
houseplant that has quietly given up — on its owner, on the watering
schedule, on pretending the windowsill is fine. The line below does
not beg and does not lean: it has stopped reaching for the light and
leaves the next move to the sun.

The program validates both limits up front (raising ``ValueError``
with a clear message if either is broken) before writing
``entry.txt`` into the directory named by ``MAKEFUN_OUTPUT_DIR``
(default ``/output``), UTF-8 encoded, with a trailing newline.
"""

import os
from pathlib import Path

MAX_CHARS = 160

ENTRY = (
    "Water me or don't — I've stopped leaning toward the light; "
    "if the sun wants me, it knows where this windowsill is."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it fits the bounty gate.

    The gate is 1-160 characters on a single line. Anything else is a
    programming error in this file, so fail loudly instead of writing
    an entry the checker would reject.
    """
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    return entry


def output_dir() -> Path:
    """Directory for ``entry.txt``, created if it does not exist yet."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def main() -> None:
    entry = validate(ENTRY)
    (output_dir() / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
