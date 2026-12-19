# Smart Fridge 2 AM

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/usb-star001/smart-fridge-2am/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/usb-star001/smart-fridge-2am/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun bounty [What Your Smart Fridge Judges You For at 2 AM](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054): a small program that writes exactly one short sentence — the message a smart fridge sends to the family group chat after the fourth 2 AM door opening.

## The line

> 2 AM, fourth opening: Grandma is eating Dad's labelled pie straight from the tin whispering "he owes me", and family, he does — Dad ate her last trifle cherry at midnight.

171 characters (174 bytes with the trailing newline), inside the 180-character cap.

## Why it fits the brief

- **Premise in the first words:** 2 AM and the fourth opening open the line, and the fridge addresses the family directly — this is a group-chat post, not a diary entry.
- **A named-person collision:** Grandma is eating Dad's labelled pie straight from the tin — a specific victim, a specific excuse ("he owes me"), and a visual anyone can see at a glance.
- **The fridge judges, with evidence:** instead of merely witnessing, the fridge rules on Grandma's claim — "and family, he does" — because it watched the first offence too.
- **The punchline escalates in the final words:** Dad ate her last trifle cherry at midnight grounds Grandma's debt, mirrors pie-for-cherry revenge, and reframes the whole scene — Grandma is not stealing, she is collecting.
- **One sentence, clean and quotable:** family-friendly English that reads as a chat message and earns its place in the group chat.

## Run

```sh
python3 main.py
```

Writes the line deterministically to `/output/entry.txt` (UTF-8). Every run produces byte-identical output.
