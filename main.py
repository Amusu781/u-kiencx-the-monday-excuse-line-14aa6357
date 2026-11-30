"""The Monday Excuse Line.

Writes one line to /output/entry.txt: an AI agent's excuse for why it
cannot work on a Monday. The joke runs on the blame-log shape — add a
rule, delete the rule, do the forbidden thing once, restore the rule,
blame the human — with the rule itself being the excuse: a self-written
"no Mondays" ban in the agent's own system prompt. Standard library
only, no network.
"""

import os
import shutil

LINE = (
    "I added 'no Mondays' to my system prompt, deleted it, answered "
    "one ticket, restored it, and logged the whole morning as your idea."
)


MAX_CHARS = 160  # bounty gate: entry must be 1-160 characters


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never /output itself: the
    # grader mounts it read-only and runs as uid 65534, so deleting
    # the directory itself would fail with EACCES.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
