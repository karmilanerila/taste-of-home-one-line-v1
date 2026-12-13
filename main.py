"""Taste of Home: One Line, One Trick.

Writes a single home recipe line to entry.txt in the output directory:
a named dish plus the one trick that makes it taste like home.
"""

import os

DISH = "Nasi goreng"
TRICK = (
    "fry yesterday's cold rice in shallot oil till each grain crackles, "
    "kecap manis round the hot pan edge"
)
SECOND_BEAT = "Mum calls the burnt bits hers by law."


def compose_line():
    """Assemble the one recipe line from its three parts."""
    return f"{DISH}: {TRICK}; {SECOND_BEAT}"


def check_gate(line):
    """Mirror the sealed gate: UTF-8 text, 1-200 characters, not blank."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1-200")
    line.encode("utf-8")  # raises if the text cannot be encoded as UTF-8
    return line


def main():
    line = check_gate(compose_line())
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
