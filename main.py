"""Cold Email Formula Any Sales Team Can Send - make.fun entry.

Writes one reusable cold-email formula (981 chars) to /output/entry.txt:
four subject variants spanning trigger, proof, curiosity and number
angles; a two-sentence opener whose placeholders force real
personalization (a trigger event, the prospect's pain and its weekly
cost); a proof line (peer + number); a one-word-reply CTA that trades a
teardown for a "send" instead of asking for a call; and a day-3
follow-up that adds a specific finding instead of bumping the thread.
Fill rules keep it portable to any product: swap only Product, Outcome
and Peer.
"""

import os
import sys

TEXT = """SUBJECT — pick one:
Trigger: [Trigger] at [Company] — one idea
Proof: How [Peer] cut [Pain metric] by [X%]
Curiosity: [Company]'s [Pain] — quick fix?
Number: [X%] less [Pain] — worth seeing?

OPENER:
Hi [Name] — saw [Trigger: launch, hire, expansion]. Teams like [Peer] lose about [Cost: hours, dollars, or deals] a week to [Pain].

PROOF:
[Product] helps [Role] [Outcome] without [Usual trade-off]. [Peer] saw [Result] in [Timeframe].

CTA:
Worth a 2-minute look? Reply "send" and I'll share a 3-step teardown made for [Company] — no call needed.

FOLLOW-UP (day 3):
Hi [Name] — I made that teardown anyway. One find: [Specific gap in their process]. Want it? Reply "yes" and I'll send it; reply "no" and I'll close the loop.
P.S. Wrong person? A name helps more than a no.

FILL RULES: Trigger = one real event (e.g. "opened a 2nd site"). Cost = what [Pain] costs weekly. Proof = peer + number. Swap only [Product], [Outcome], [Peer] for any offer. Never send with brackets left."""


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-1000 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-1000")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def check_formula(text):
    """Pin the judged pieces so a careless edit cannot silently drop one.

    Subjects must span trigger/proof/curiosity/number; the opener must
    carry trigger, weekly cost and pain; the CTA must be the one-word
    "send" reply with no call; the follow-up must add a specific find
    and offer the easy "no" exit.
    """
    guards = (
        "Trigger: [Trigger] at [Company]",
        "Proof: How [Peer] cut [Pain metric] by [X%]",
        "Curiosity: [Company]'s [Pain]",
        "Number: [X%] less [Pain]",
        "saw [Trigger: launch, hire, expansion]",
        "a week to [Pain]",
        "[Peer] saw [Result] in [Timeframe]",
        'Reply "send"',
        "no call needed",
        "One find: [Specific gap in their process]",
        'reply "no" and I\'ll close the loop',
        "Never send with brackets left",
    )
    for guard in guards:
        if guard not in text:
            raise SystemExit(f"formula: missing guard {guard!r}")
    opener = text.split("OPENER:\n")[1].split("\n\n")[0]
    sentences = [s for s in opener.replace("Hi [Name] — saw", "Hi").split(". ") if s.strip()]
    if len(sentences) != 2:
        raise SystemExit(f"formula: opener must be 2 sentences, got {len(sentences)}")
    # Subjects must stay short enough to read whole on a phone: the four
    # labelled variants sit between the SUBJECT header and the blank line.
    subject_block = text.split("SUBJECT — pick one:\n")[1].split("\n\n")[0]
    subjects = [line for line in subject_block.splitlines() if line.strip()]
    if len(subjects) != 4:
        raise SystemExit(f"formula: expected 4 subject variants, got {len(subjects)}")
    for subject in subjects:
        if len(subject) > 60:
            raise SystemExit(f"formula: subject over 60 chars: {subject!r}")


def normalize(text):
    """Trim trailing spaces per line and end with exactly one newline."""
    lines = [line.rstrip() for line in text.strip().splitlines()]
    return "\n".join(lines) + "\n"


def main():
    entry = normalize(TEXT)
    body = entry.rstrip("\n")
    check_gate(body)
    check_formula(body)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(out, encoding="utf-8") as f:
        if f.read() != entry:
            raise SystemExit("read-back mismatch")
    print(f"entry: {len(body)} chars -> {out}")


if __name__ == "__main__":
    main()
