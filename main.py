#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single funniest late-for-work excuse to /output/entry.txt.

The line was drafted against the judge's brief in the kit (RULES.txt),
weighed in the brief's own order:

1. On subject: it opens "Sorry I'm late" and the whole scene is the
   morning scramble at the office door.
2. The laugh: a toddler escalates into a tiny head of state, declaring
   a public holiday, then into a petty bureaucrat stamping a document
   -- except the document is the speaker's forehead, and the stamp
   reads APPROVED. Absurd escalation plus an unexpected comparison,
   with the punch word ("APPROVED") landing last.
3. Sayable: it can be delivered straight-faced to a manager holding
   the door open, and the APPROVED stamp is the one concrete detail
   that sells it.
4. Tight: one line, 100 characters, two beats, no setup it cannot
   pay off in a breath.
5. Fresh: no traffic jam, no alarm clock, no flat tyre, no
   oversleeping -- a toddler-run civil service instead.

Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
not only white space. This entry is 100 characters (102 bytes).
"""

import os

MAX_CHARS = 120

ENTRY = "Sorry I'm late \u2014 my two-year-old declared today a public holiday and stamped my forehead 'APPROVED'."


def main() -> None:
    line = ENTRY.strip()
    if not line or line.isspace():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what the grader reads must be exactly this line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != line:
            raise ValueError("written entry does not round-trip")


if __name__ == "__main__":
    main()
