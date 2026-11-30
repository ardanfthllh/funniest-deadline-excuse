"""The Funniest Deadline Excuse — make.fun Mini ($2).

Entry for @ardanfthllh. Run: python3 main.py

The program assembles one excuse line from its parts, checks it against
the competition gate (UTF-8 text, 1 to 120 characters, a single line),
and writes it to /output/entry.txt for the judge.

Why this line: the judge rewards a real excuse a human would actually
say, a concrete detail, and fresh wording. A dog closing the file is
concrete, the blame-flip punchline is the surprise, and nothing in it
is a stock excuse like "my alarm didn't go off".
"""

import os

# --- The excuse, built from its parts -------------------------------------
#
# Drafts rejected while writing this:
#   "My alarm didn't go off." — too familiar, no concrete detail.
#   "The printer ate my report and my dog ate the printer." — a written
#     gag with a visible setup, not something a person would say out loud.
# The kept line escalates once (sat -> closed the file) and then flips
# the blame onto the speaker, which is where the laugh lives.

SUBJECT = "My dog"
MISHAP_FIRST = "sat on my laptop"
MISHAP_SECOND = "closed the file"
PUNCHLINE = "looked at me like I was the problem"

# Gate limits from the competition rules (RULES.txt, "The gate").
# Gate note: checked locally 2026-11-30 — entry is 87 chars, one line,
# inside the 1-120 char gate; writes /output/entry.txt without removing it.
# Local run: OUTPUT_DIR=/tmp/out-excuse python3 main.py -> entry.txt, 87 chars.
MIN_CHARS = 1
MAX_CHARS = 120


def assemble_excuse() -> str:
    """Join the parts into one spoken-sounding sentence."""
    return (
        f"{SUBJECT} {MISHAP_FIRST}, {MISHAP_SECOND}, "
        f"and then {PUNCHLINE}."
    )


def validate_excuse(text: str) -> str:
    """Enforce the gate: one line, 1-120 chars, not only whitespace."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("excuse is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must be a single line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"excuse is {len(cleaned)} chars, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    return cleaned


def output_dir() -> str:
    """The grader mounts /output; locally, honour OUTPUT_DIR for testing."""
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return override
    return "/output"


def write_entry(text: str) -> str:
    """Write the entry text. Never delete the output folder: the grader
    mounts it, so removing it fails the run. Just create it if missing
    and overwrite the file inside it."""
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def generate_entry() -> str:
    """Assemble and validate the entry line."""
    return validate_excuse(assemble_excuse())


if __name__ == "__main__":
    entry = generate_entry()
    print(entry)
    print(f"({len(entry)} chars)")
    written = write_entry(entry)
    print(f"wrote {written}")
