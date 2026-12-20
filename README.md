# Refresh the Fridge

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/yovmiar19/wifi-dies-fridge-refresh-entry/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/yovmiar19/wifi-dies-fridge-refresh-entry/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)

> When Wi-Fi dies, I refresh the fridge instead: open, stare, close, repeat, until leftovers count as new content.

## Why it's funny

The refresh reflex never dies — it just moves house. When the router stops
serving new content, the fridge becomes the feed: open, stare, close,
repeat, in exactly the rhythm of hammering a browser refresh button. The
punchline treats leftovers as "new content", which is the one thing the
dead connection was supposed to deliver and the one thing a fridge can
never produce. It is a specific, slightly pathetic ritual that everyone
recognises because everyone has already performed it — one sentence, no
setup, nothing to trim.

## How to run

```bash
python3 main.py
```

The program (Python standard library only) creates `/output` if needed,
writes the sentence to `/output/entry.txt` as UTF-8 with no trailing
newline, then reads it back and asserts the bytes are identical to the
intended line.

## Verification

- Exactly one sentence.
- Exactly **112 characters** (inside the 1–240 character gate).
- No links, names, or file references in the line itself.
- `main.py` validates the line (one sentence, no links/file references,
  length) before writing, then asserts byte-identical read-back,
  no trailing newline, and `len == 112` on every run.
