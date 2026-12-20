"""Refresh the Fridge — a one-sentence backup plan for total Wi-Fi death.

The gag: when the router stops serving new content, the refresh reflex
does not die with it — it just moves house. The fridge becomes the feed.
Open, stare, close, repeat: exactly the browser-refresh loop, except the
only thing that can possibly update is your hope that the leftovers have
somehow become something new since you checked ninety seconds ago.

That is why the line works as a single sentence. It names the disaster
(Wi-Fi dies), swaps in a specific and slightly pathetic ritual (refreshing
the fridge), mirrors the real refresh cycle in four verbs, and lands the
punchline by treating leftovers as "new content" — the thing the dead
connection was supposed to deliver. No setup, no second sentence, nothing
to trim: the whole backup plan is one repeatable loop anyone can picture
and, honestly, has already performed.

This program writes that one sentence, exactly, to /output/entry.txt as
UTF-8 with no trailing newline, then reads it back and asserts the bytes
are identical and the length is 112 characters.
"""

from pathlib import Path

LINE = (
    "When Wi-Fi dies, I refresh the fridge instead: "
    "open, stare, close, repeat, until leftovers count as new content."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the one-liner to /output/entry.txt and verify it byte-for-byte."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")
    OUTPUT_PATH.write_bytes(payload)

    written = OUTPUT_PATH.read_bytes()
    assert written == payload, "entry.txt bytes differ from the intended line"
    assert len(written.decode("utf-8")) == 112, "entry.txt must be 112 characters"
    print(written.decode("utf-8"))


if __name__ == "__main__":
    main()
