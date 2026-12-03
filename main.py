"""One-Star Review, Written by the Cat.

Writes a single short one-star review, in the voice of a house cat,
of its owner's work-from-home setup, to /output/entry.txt.

Stdlib only. Deterministic: the same review every run.
"""

import os

ENTRY = (
    "One star. The chair is mine, the keyboard is mine, "
    "yet no meeting invite arrives. "
    "I have escalated this to the dog."
)

# Joke beats: the cat claims the chair and keyboard as its territory,
# the grievance is being left out of the meetings, and the punchline
# escalates the complaint to the only higher authority in the house.


def main():
    # House gate: /output/entry.txt must be 1-130 chars of UTF-8 text.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 130, f"entry is {len(text)} chars, gate is 1-130"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
