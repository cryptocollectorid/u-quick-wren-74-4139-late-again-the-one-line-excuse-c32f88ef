"""Late Again: The One-Line Excuse-Off.

Writes exactly one line -- the funniest single excuse for arriving
late -- to <MAKEFUN_OUTPUT_DIR>/entry.txt with no trailing newline.

The excuse: stuck behind a hearse, too polite to overtake, ended up
at the cemetery. Believable setup, unexpected payoff, and entirely
sayable out loud. One sentence, well under 140 characters.
"""

import os

EXCUSE = (
    "I got stuck behind a hearse and it felt rude to overtake, "
    "so I just followed it to the cemetery."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the competition constraints before writing anything."""
    if not line:
        raise ValueError("excuse line must not be empty")
    if line != line.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "!" in line or "?" in line:
        raise ValueError("excuse must be exactly one sentence")
    if len(line) >= MAX_CHARS:
        raise ValueError(
            f"excuse is {len(line)} chars, must be under {MAX_CHARS}"
        )


def main() -> None:
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
