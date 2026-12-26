"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "I snapped at 7:12 outside Priya's landlord viewing in that downpour "
    "because if I'd held, she'd have signed the damp flat, and I refuse "
    "to be blamed for her next twelve months of rent."
)


def main() -> None:
    # Gate guard: one sentence, at most 200 characters, nothing else.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1, LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
