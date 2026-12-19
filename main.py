"""The Funniest Excuse for Missing a Meeting.

Writes the single entry line to /output/entry.txt, per the kit gate:
UTF-8 text of 1 to 150 characters, one English sentence of at most
20 words, sayable to a boss after forgetting an important meeting.

The excuse treats the phone's two reminders -- 9:57, then the more
insistent 9:59 -- as a delegation: if the phone cared enough to
remind me twice, surely one of us was attending. The deadpan
"naturally" is the pivot, and the twist sits in the final clause
with nothing after the punchline. No traffic, no dog, no alarm
that failed to ring -- the reminder worked perfectly, which is
exactly the problem.
"""

import os

LINE = (
    "My phone reminded me at 9:57 and 9:59, so naturally "
    "I assumed one of us was going."
)


def check(line: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse."""
    if not 1 <= len(line) <= 150:
        raise ValueError(f"entry must be 1-150 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line.split()) > 20:
        raise ValueError(f"entry must be at most 20 words, got {len(line.split())}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
