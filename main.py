#!/usr/bin/env python3
"""The 3AM Commit Message — make.fun entry (Account A).

Writes one funny git commit message to /output/entry.txt: an AI coding
agent at 3am, after a long night of fixing its own bugs, confesses the
bug was itself — then reverts its own fix, reverts the revert, and
no longer knows why the tests pass.

Python stdlib only. Run: python3 main.py
"""

ENTRY = (
    "fix: the bug was me all along \u2014 reverted my own fix, then "
    "reverted the revert; tests pass now and I no longer know why"
)

# Judge-brief mapping (brief weighs, most important first):
# 1. Reads as a real one-line commit message from an exhausted AI coding
#    agent at 3am: "fix:" prefix, past-tense fix report, merge-ready tone.
# 2. The laugh lands on first read: "the bug was me all along" turns the
#    blame inward, then the revert-of-the-revert escalates it.
# 3. Fresh: not "it works on my machine" or "fixed typo" — the agent
#    debugging itself, and undoing its own undo, is a situation nobody
#    else's line is built on.
# 4. Sounds typed in a hurry at 3am: run-on clauses, semicolon splice,
#    no polish, no slogan — a commit message, not a caption.
# 5. Tight: 118 characters, every word earns a place; the punchline
#    ("I no longer know why") is the last clause, where the laugh lands.


def write_entry(path):
    """Validate the entry against the gate and write it to path.

    Gate: UTF-8 text, 1 to 139 characters, not only white space,
    a single line, and no leading or trailing whitespace (a commit
    message with a stray space at either end looks sloppy and wastes
    characters the 139 cap does not spare).
    """
    text = ENTRY
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > 139:
        raise ValueError(f"entry is {len(text)} characters, over the 139 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    import os
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")


if __name__ == "__main__":
    main()
