"""Hot Take entry for make.fun's "Hot Take" bounty.

Writes one line (1-199 characters): a controversial but true take on
AI coding agents, as a single sentence with no hedging, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no network, no fonts.
Entry validated against the gate before writing: 143 characters.
"""

import os

ENTRY = (
    "The most dangerous AI coding agent isn't the one that writes wrong code "
    "\u2014 it's the one that writes code so plausible nobody bothers to read it."
)


def validate_entry(text):
    """Gate: UTF-8 text, 1-199 characters, not only whitespace, one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must be a single sentence ending with '.'")
    text.encode("utf-8")
    return text


def main():
    entry = validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
