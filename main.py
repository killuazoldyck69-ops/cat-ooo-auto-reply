"""Cat's Out-of-Office entry: writes the cat's one-line auto-reply.

The joke is the collision of office language with cat priorities: the owner
is demoted to "my servant", the keyboard becomes a bed, and "forwarding"
urgent matters means knocking objects off the desk onto the floor.
"""

import os

LINE = (
    "Out of office: my servant is on vacation, so I'm sleeping on the "
    "keyboard and forwarding all urgent matters to the floor, one "
    "knocked-off mug at a time."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, so write the line
    # exactly as it should be judged.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
