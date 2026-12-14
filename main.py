"""The Honest Excuse: one line for the boss.

A confession instead of an alibi. The easy ninety percent fell on
Monday; the last tenth turned into a week-long negotiation with
nobody but the speaker. Deadpan, specific, and the twist sits in
the final clause where it belongs.
"""

import os

LINE = (
    "I did the easy 90% on Monday and have spent the rest of the week "
    "emotionally negotiating with the last 10%."
)


def main() -> None:
    # Competition gate: UTF-8 text, 1-280 characters, not only white
    # space. Assert it here so a bad edit fails loudly, not silently.
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry is one line"
    LINE.encode("utf-8")  # raises if the line is not valid UTF-8 text

    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets a
    # local run redirect the same file without touching the line.
    # No trailing newline: exactly one line, byte for byte.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
