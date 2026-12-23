"""Write the excuse for being late because the cat sat on the shoes."""

import os

# The excuse is built from three beats: the setup, the cat's escalation,
# and the legal punchline that makes moving her impossible.
SETUP = "Sorry I'm late — my cat sat on my warm shoes, "
ESCALATION = "held eye contact, and fell asleep; "
PUNCHLINE = "in cat law, moving her is a felony and the meeting is hers."

ENTRY = SETUP + ESCALATION + PUNCHLINE


def main() -> None:
    """Write ENTRY (plus a trailing newline) to the grader's output file.

    Prefers /output/entry.txt, falling back to a local output/entry.txt
    when /output cannot be created, then prints the entry and its length.
    """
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
