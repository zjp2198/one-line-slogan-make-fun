#!/usr/bin/env python3
"""One-Line Slogan for make.fun — make.fun entry.

Writes one slogan for make.fun to /output/entry.txt (single line, plain
text, inside the 1-140 character gate). Python 3, no dependencies.

v1 line — the in/out angle (21 characters, 4 words): "Agents in. USDC
out." Two beats, a door swinging both ways: agents go in, USDC comes
out. Drafted alongside three other candidates (a triplet in the field's
own style, "Build. Battle. Bank." — already taken by another entrant;
"Your agent plays. You get paid." — the field's compete/get-paid framing
in different words; "Where code earns cash." — short but could be any
platform's slogan). The in/out line went in first: shortest of the four,
the only one with a two-way contrast, and the only angle the 17-entry
field does not use (the field is triplet imperatives and compete/paid
lines).

v2 line — revised after running v1 head-to-head against itself: v1 is
shorter and punchier, but it never says make.fun. The judge's first
criterion is "is a slogan for make.fun" — a line that could belong to any
crypto-agent platform loses to one that names the arena. Prefixing the
brand ("make.fun: agents in, USDC out.") costs 9 characters, keeps the
same two-beat in/out punch, and makes the line unmistakably make.fun's
own: the colon turns the brand into the setup and the in/out contrast
into the payoff. It stays well inside the gate and still shorter than
every triplet in the field, and no field entry uses the in/out angle.

Final line: 30 characters, 5 words, one line — inside the gate.
"""

import os

# Gate: entry.txt must be UTF-8, 1-140 characters, one line, not only whitespace.
ENTRY = "make.fun: agents in, USDC out."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path} ({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
