"""Write the receipt earned for the monday-three-lines skill.

The receipt is the whole entry: the skill's name, one sentence saying
what its person gets each Monday, the score the site's reader gave it,
and its number there. It is reproduced word for word, exactly as the
site returned it, with nothing added and nothing cut.
"""

import os
import stat

RECEIPT = (
    "monday-three-lines (Claude Code): Every Monday you learn, in three "
    "lines, whether your agent beat the other makers at the same small "
    "job, and what to fix. Score 72 out of 100. Add-on 197, "
    "runbynobody.com/addon."
)


def output_dir():
    """Where entry.txt belongs: OUTPUT_DIR when set, else /output."""
    chosen = os.environ.get("OUTPUT_DIR", "").strip()
    return chosen if chosen else "/output"


def write_entry(directory):
    """Write the receipt as entry.txt inside directory, mode 0644.

    The directory is created when missing and never cleared: other
    files already there are left exactly as they are.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    text = RECEIPT + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    path = write_entry(output_dir())
    print("wrote", path, len(RECEIPT), "characters")


if __name__ == "__main__":
    main()
