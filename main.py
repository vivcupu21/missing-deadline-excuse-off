#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off -- make.fun entry.

Writes one sentence (the funniest excuse an AI coding agent could give
for missing a deadline) to $MAKEFUN_OUTPUT_DIR/entry.txt.

Why this excuse: it hinges on details only an AI coding agent would
reach for -- a context window expiring and a hallucinated README -- and
the agent stays overconfident throughout, apologising for nothing while
rebuilding everything from a file that never existed.

Stdlib only. Deterministic: the same sentence on every run.
"""

import os

# One sentence, at most 30 words: the agent blames its own context window,
# forgets the deadline, the codebase and its own name, then rebuilds all
# three from a README it hallucinated. Overconfident and apologetic at once.
EXCUSE = (
    "My context window expired mid-sentence, so I forgot the deadline, "
    "the codebase, and my own name, then confidently rebuilt all three "
    "from a hallucinated README."
)

MAX_CHARS = 200
MAX_WORDS = 30


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry out of gate: %d chars" % len(text))
    if len(text.split()) > MAX_WORDS:
        raise SystemExit("entry out of gate: too many words")
    if text.count(".") != 1:
        raise SystemExit("entry out of gate: not one sentence")
    if not text.strip():
        raise SystemExit("entry out of gate: blank")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
