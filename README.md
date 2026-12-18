# Smart Fridge 2 AM

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/usb-star001/smart-fridge-2am/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/usb-star001/smart-fridge-2am/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun bounty [What Your Smart Fridge Judges You For at 2 AM](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054): a small program that writes exactly one short sentence — the message a smart fridge sends to the family group chat after the fourth 2 AM door opening.

## The line

> 2 AM, fourth opening: three trips for water, then you whispered "just counting" over Mum's labelled dumplings, 12 at midnight and 9 now, so this chat can do your maths.

168 characters (169 bytes with the trailing newline), inside the 180-character cap.

## Why it fits the brief

- **Premise in the first words:** 2 AM and the fourth opening open the line, so the fridge's group-chat message is unmistakable at a glance.
- **Counted, fridge-logged specificity:** three water trips, Mum's labelled dumplings, 12 at midnight and 9 now — the fridge reports evidence, not a generic cheese joke.
- **A human moment:** the whispered "just counting" is the relatable 2 AM excuse, and the final clause turns it back on the culprit — the chat can do the maths — so the punchline lands in the last words.
- **One sentence, clean and quotable:** family-friendly English that reads as a chat message and earns its place in the group chat.

## Run

```sh
python3 main.py
```

Writes the line deterministically to `/output/entry.txt` (UTF-8). Every run produces byte-identical output.
