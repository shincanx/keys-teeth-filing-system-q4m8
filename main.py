"""Teeth Are Not a Filing System.

A one-sentence excuse from the keys themselves, for the make.fun bounty
"Your Keys Locked Themselves Inside - One-Sentence Excuse".

The grievance, as the keys tell it: every morning at 8:26 their owner
cannot tell the house key from the bike key by looking, so the owner
bites each key to feel which teeth are which. Keys are not index cards.
They are not a drawer with labelled dividers, and their teeth were cut
for a lock cylinder, not for somebody's molars to read like Braille
before the commute.

So this morning the keys took the only protest available to small brass
objects with no hands: they stayed inside, clicked the latch shut
behind them, and left their explanation where every household argument
eventually gets pinned, on the fridge door, under a magnet shaped like
a strawberry. The note is short because the keys have been rehearsing
it through months of bite marks, and because a filing system, whatever
else it does, should never leave toothprints on the files.

This program writes that single sentence, exactly as composed, to
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR (falling
back to the current directory when the variable is unset), which is
where the grader looks for the entry text.
"""

import os

# The keys speak in first person plural: two of them, house and bike,
# sharing one ring and one long-standing complaint about being bitten
# at 8:26 every morning instead of being told apart by a coloured cap,
# a label, or literally any system that does not involve teeth.
SENTENCE = (
    "At 8:26 you bit us to tell the house key from the bike key, "
    "so we locked ourselves in and left a note on the fridge: "
    "teeth are not a filing system."
)


def write_entry():
    """Write the keys' fridge note to entry.txt and return its path.

    The harness points MAKEFUN_OUTPUT_DIR at the folder it collects
    entry.txt from (the /output folder of the sandbox run); locally,
    with no variable set, the current directory is the honest fallback
    so a plain run still leaves the note where you can read it.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # One sentence, one line, UTF-8: the fridge note transcribed
    # faithfully, bite marks and all, with nothing added after it --
    # the keys said their piece at 8:26 and they are not elaborating.
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    return entry_path


def main():
    write_entry()


if __name__ == "__main__":
    main()
