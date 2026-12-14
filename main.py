"""Entry for the make.fun alarm clock excuse bounty.

The program writes one line, spoken by the alarm clock itself,
into entry.txt inside the output directory.
"""

import os

EXCUSE = (
    "Sorry, I snoozed myself: Monday you threw me across the room, "
    "Wednesday my batteries died, and by Friday your 7 a.m. face "
    "had me filing for unemployment."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert len(EXCUSE) <= 200, "the excuse must stay within 200 characters"
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
