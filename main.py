"""The One-Liner Room: Funniest Programmer Joke - make.fun entry.

Writes one funny single-line programmer joke to entry.txt.
Stdlib only, no network, deterministic.

The joke is told in a plain spoken voice, about on-call life every
programmer recognises: the team rule is that whoever breaks prod buys
lunch, and the twist lands in the last words - the CTO is the one
buying lunch, so the CTO broke prod. Every word pulls toward the
laugh: on-call, breaks prod, buys lunch, CTO.
"""

import os

# One line, 74 characters, pure ASCII so bytes equal characters.
# The gate (RULES.txt) allows 1-140.
LINE = "Our on-call rule: whoever breaks prod buys lunch. The CTO is buying lunch."

# Enforce the gate locally: a line outside 1-140 characters is refused.
assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
