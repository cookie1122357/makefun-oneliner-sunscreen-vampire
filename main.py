"""Entry for the make.fun one-liner "Sell Sunscreen to a Vampire".

This program keeps a single sales line aimed at a vampire and writes it
out to entry.txt, which is the only file the competition's judge looks at.
"""

import os

ENTRY = "SPF 100: because bursting into flames halfway through 'I vant to suck your blood' ruins the entrance."

LIMIT = 199


def run():
    """Clean the pitch, check it fits the gate, and save it as entry.txt."""
    line = ENTRY.strip()
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(
            f"entry length {len(line)} is outside the allowed 1..{LIMIT} range"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    run()

# The judge only ever reads entry.txt; nothing else in this repo is scored.
