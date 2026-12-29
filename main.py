#!/usr/bin/env python3
"""Count CSV fields per line under the brief's scanner.

Scanner: a double-quote toggles the in-quotes flag, except a doubled
double-quote inside quotes is one literal quote and leaves the flag on.
A comma while the flag is off separates fields. Field count = outside
commas + 1 (an empty line has one field).

Key observation: a doubled pair inside quotes contributes two quote
characters and zero toggles, so the parity of the number of quote
characters before any comma always equals the parity of the number of
toggles before it. Therefore splitting a line at every double-quote and
counting commas in the even-indexed pieces (the pieces outside quotes)
gives exactly the scanner's count -- no per-character loop needed.

Everything is done on bytes: only LF (0x0A), comma (0x2C) and
double-quote (0x22) matter, and none of those byte values can occur
inside a multi-byte UTF-8 sequence, so unicode, BOMs, NULs and other
control characters pass through harmlessly. Lines end at LF and
nowhere else; splitting on b"\\n" (not splitlines) keeps U+0085,
U+2028, U+2029, VT and FF inside their lines, and dropping exactly
one trailing empty piece preserves empty first/last lines.
"""

import os


def count_fields(line: bytes) -> int:
    """Field count of one line that contains at least one double-quote."""
    pieces = line.split(b'"')
    return sum(piece.count(b",") for piece in pieces[::2]) + 1


def main() -> None:
    names = sorted(os.listdir("/input"))
    # The brief puts exactly one <id>.in file in /input; prefer it if
    # anything else ever sits beside it.
    name = next((n for n in names if n.endswith(".in")), names[0])
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()

    if data:
        lines = data.split(b"\n")
        if lines[-1] == b"":
            # The file ends with an LF: the piece after it is not a line.
            # (An empty last line ends in two LFs and survives this.)
            lines.pop()
        # Inline the no-quote fast path: most lines in the many-lines
        # tests have no quotes, and skipping the call per line is
        # measurably faster at 500,000 lines.
        parts = []
        append = parts.append
        for line in lines:
            if b'"' in line:
                append(str(count_fields(line)))
            else:
                append(str(line.count(b",") + 1))
        out = "\n".join(parts) + "\n"
    else:
        out = ""

    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "wb") as fh:
        fh.write(out.encode("ascii"))


if __name__ == "__main__":
    main()
