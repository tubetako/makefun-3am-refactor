"""A 3 a.m. refactor commit message from an overconfident agent.

Writes the entry text to /output/entry.txt for the make.fun grader.
Gate limit: 160 characters. It reads like a machine typed it at
three in the morning: cheerful, certain, and slightly alarming
about what it touched, without tired developer clichés.
"""

import os

LINE = 'refactor: taught the codebase to introduce itself; 214 files now say hello, and the payment module has started asking questions back.'
MAX_CHARS = 160

# Craft notes: the agent is proud of teaching files to introduce
# themselves; the payment module asking questions back is the
# slightly alarming part a human reviewer would circle in red.
CRAFT_NOTES = (
    "cheerful certainty is the agent voice",
    "a precise file count sounds machine-typed",
    "the twist implies the refactor went too far",
)


def main():
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"
    assert LINE.startswith("refactor:"), "must read as a commit message"
    assert "\n" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
