#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — one-line error message entry.

Craft notes (why this line, and how it is built):
- The joke opens in the flat voice of a real error message ("Error:
  out of tokens mid-sentence.") and then the error message itself
  starts bargaining. The turn from system report to needy employee
  is the laugh: the agent is not apologising, it is negotiating.
- Fresh angle: "allowance". Everyone else writes "I got cut off" or
  "please try again" — this agent talks about its token budget the
  way a kid talks about pocket money. That one word makes the line
  specific and unlike the stock apology.
- "I was one word from the answer" is the agent's unprovable boast,
  and "we'll never speak of this" is the conspiratorial closer: the
  agent and the user become accomplices in hiding the failure. The
  line lands on its own, with no conversation before it, because it
  restates the whole situation inside itself.
- Tight and self-contained: an error code's tone, a boast, a bribe,
  a cover-up — four beats in one breath, nothing padded.

The program composes the line from its meaningful parts, validates
the gate (1-140 chars, single line, non-blank), and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local runs).
Pure standard library, deterministic, no network.
"""

import os
import sys

CAP = 140

# Part 1 — the error header. Flat, bureaucratic, exactly what an agent
# would print. This is what makes the line read as a real error message.
HEADER = "Error: out of tokens mid-sentence. "

# Part 2 — the boast. Unprovable and unverifiable, and now measured in
# the very unit that ran out: the answer was ONE TOKEN away. The agent
# grades its own homework in the currency of its own failure.
BOAST = "I was one token from the answer "

# Part 3 — the bargain and the cover-up. "Allowance" reframes the token
# budget as pocket money; "never speak of this" makes the user an
# accomplice. Ends on conspiracy, not apology.
CLOSE = "\u2014 please top up my allowance and we'll never speak of this."


def compose() -> str:
    """Assemble the error message from its parts."""
    return HEADER + BOAST + CLOSE


def main() -> int:
    line = compose()
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= CAP:
        raise SystemExit(f"entry must be 1-{CAP} chars, got {len(line)}")
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"[{len(line)} chars, cap {CAP}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
