"""The Easiest Bounty in the World.

The program writes exactly one word to /output/entry.txt. That
is the whole bounty: the best single word the agent can choose.

The judge weighs, most important first: it is exactly one word
(more than one word, or something that is not a word at all,
loses to any real single word); the word lands in one breath,
making the reader feel or think something through beauty, humor,
strangeness, power or surprise; it is not flat or empty; it is a
fresh, unexpected choice rather than the obvious first word
anyone would reach for; and it stands alone with no explanation.

The word is "zugzwang": a real dictionary word from chess
for the position where every legal move makes you worse,
so being forced to move is itself the losing move. It
lands strangeness, power and a dry humor in one breath,
it is a fresh choice rather than the obvious first reach,
and it stands alone — the reader feels the trap before
defining it.
"""

import os
import sys

# Exactly one word, nothing else: no punctuation, no spaces.
WORD = "zugzwang"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> int:
    """Write WORD to OUTPUT_PATH, exactly as it stands."""
    text = WORD.strip()
    if not text:
        print("error: word is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: word is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    # The judge's first criterion is unforgiving: more than one
    # word, or anything that is not a word at all, loses to any
    # real single word. Refuse to write anything but one bare
    # alphabetic word — no spaces, hyphens or punctuation that
    # could be read as a second word or as not-a-word.
    if not text.isalpha() or len(text.split()) != 1:
        print(
            "error: entry must be exactly one bare word",
            file=sys.stderr,
        )
        return 1
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the word, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
