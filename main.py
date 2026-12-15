"""The Honest Excuse: print one honest excuse for a missed deadline."""

import os

LINE = (
    "I was waiting for your approval, then found your Tuesday thumbs-up "
    "buried under 43 reactions to a photo of the office dog."
)


def main() -> None:
    # Explicit raises (not assert) so the gate still holds under `python -O`.
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    LINE.encode("utf-8")

    print(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        # newline="" keeps the file byte-identical on every platform.
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
