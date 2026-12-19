"""Smart Fridge 2 AM — writes the fridge's family group-chat line.

The kit runs this program and reads /output/entry.txt. The output must
be UTF-8 text of 1 to 180 characters: exactly one sentence, the message
a smart fridge sends to the family group chat after the fourth 2 AM
door opening. The program is deterministic: it writes the same line on
every run.
"""

import os

# The fridge's group-chat message. One sentence: the fourth opening at
# 2 AM, Grandma eating Dad's labelled pie straight from the tin with a
# whispered "he owes me", and the fridge — witness and judge, with the
# evidence — ruling in her favour in the final clause: Dad ate her last
# trifle cherry at midnight. Revised after the independent gate's kill
# pass: the fridge no longer stages the theft, the Grandpa coda is cut,
# and the punchline now escalates at the end by grounding Grandma's
# debt instead of deflating into a predictable denial.
LINE = (
    "2 AM, fourth opening: Grandma is eating Dad's labelled pie "
    'straight from the tin whispering "he owes me", and family, he '
    "does — Dad ate her last trifle cherry at midnight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
