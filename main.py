"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# The entry is exactly one line; the judge reads it as written, so the phone's confession has to land in a single breath.
ENTRY = "Tell my owner I died as I lived: at 1% for three hours, pretending to be fine, quietly judging every single one of his 4 a.m. searches. Goodbye — and delete the browser history."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
