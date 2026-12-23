"""Write the excuse for being late because the cat sat on the shoes."""

import os

ENTRY = (
    "Sorry I'm late — my cat sat on my warm shoes, held eye contact, "
    "and fell asleep; in cat law, moving her is a felony and the meeting is hers."
)


def main() -> None:
    """Write the one-line entry where the grader expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
