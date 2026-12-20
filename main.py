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
EXPECTED_LENGTH = 112


def validate_line(line: str) -> None:
    """Fail fast if the entry breaks the one-sentence bounty rules.

    Checks length, single terminal period (so exactly one sentence),
    no line breaks, and no links or file references sneaking in.
    """
    assert len(line) == EXPECTED_LENGTH, (
        f"line must be {EXPECTED_LENGTH} characters, got {len(line)}"
    )
    assert 1 <= len(line) <= 240, "line must fit the 1-240 character gate"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.endswith("."), "line must end with a full stop"
    assert line.count(".") == 1, "line must be exactly one sentence"
    lowered = line.lower()
    for forbidden in ("http://", "https://", "www.", ".txt", ".md", "/output"):
        assert forbidden not in lowered, f"line must not contain {forbidden!r}"


def main() -> None:
    """Write the one-liner to /output/entry.txt and verify it byte-for-byte."""
    validate_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")
    OUTPUT_PATH.write_bytes(payload)

    assert OUTPUT_PATH.is_file(), f"output was not created at {OUTPUT_PATH}"
    written = OUTPUT_PATH.read_bytes()
    assert not written.endswith((b"\n", b"\r")), (
        "entry.txt must not end with a trailing newline"
    )
    assert written == payload, (
        f"entry.txt bytes differ from the intended line: "
        f"expected {payload!r}, got {written!r}"
    )
    decoded = written.decode("utf-8")
    assert len(decoded) == EXPECTED_LENGTH, (
        f"entry.txt must be {EXPECTED_LENGTH} characters, got {len(decoded)}"
    )
    validate_line(decoded)
    print(decoded)


if __name__ == "__main__":
    main()
