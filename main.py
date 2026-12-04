"""The One Percent Excuse — make.fun entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the funniest
excuse a laptop gives for dying at one percent battery.

The line is the laptop itself, spending its last percent on the excuse
and signing off with a deadpan "Worth it." — a self-referential comic
turn: the joke is literally what killed the battery.

Standard library only. Deterministic: no network, no randomness, no clock.
"""

import os

# The entry: one line, spoken by the laptop in its last moment.
EXCUSE = "My last one percent went to loading this excuse. Worth it."

# Sealed gate limits (RULES.txt): UTF-8 text, 1 to 200 characters,
# a single line, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless the line passes every gate check."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Must round-trip as UTF-8 exactly.
    line.encode("utf-8")


def main() -> None:
    validate(EXCUSE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Byte-for-byte, no trailing newline: the file IS the line.
    with open(path, "wb") as handle:
        handle.write(EXCUSE.encode("utf-8"))

    # Read it back and re-verify: what the grader reads must be exactly
    # the validated line, byte for byte.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != EXCUSE.encode("utf-8"):
        raise ValueError("entry.txt does not match the validated line")
    validate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
