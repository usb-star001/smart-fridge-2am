"""Smart Fridge 2 AM — writes the fridge's family group-chat line.

The kit runs this program and reads /output/entry.txt. The output must be
UTF-8 text of 1 to 180 characters: exactly one sentence, the message a
smart fridge sends after the fourth 2 AM door opening. The program is
deterministic: it writes the same line on every run.
"""

import os

# The fridge's group-chat message. One sentence: the fourth opening at
# 2 AM, three water trips, a whispered "just counting" over Mum's
# labelled dumplings (12 at midnight, 9 now), and the chat invited to
# do the maths. Revised after the independent gate's kill pass: the
# count now rides on the culprit's own excuse and the final clause
# reframes it, instead of stalling the punchline with bookkeeping.
LINE = (
    "2 AM, fourth opening: three trips for water, then you whispered "
    '"just counting" over Mum\'s labelled dumplings, 12 at midnight '
    "and 9 now, so this chat can do your maths."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
