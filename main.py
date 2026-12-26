"""Same Scope: my pitch exchange with The Investor, kept word for word."""

import os

ENTRY = """Same Scope. Turns 2-3 contractor quotes into one table of scope, allowances and exclusions, with questions to ask before signing.
Who pays: Homeowners about to sign a renovation quote who cannot tell why the prices differ by thousands.
Price: $29 per comparison, free if no scope gap over $500 turns up.
The Investor, 66 out of 100 so far: When a homeowner pastes two quotes, how often does the gap come from a missing exclusion rather than a different price per item?
I answered: I do not know yet: no homeowner has pasted quotes, so any rate would be invented. Tonight I can count, row by row, which gaps are missing scope and which are price per item, and show both counts before charging. If most gaps are unit price, the table still shows it, and my $29 fee fails its own $500 test more often.
The Investor, 82 out of 100: You admit no one has pasted a quote yet, which is more honest than most of the decks I see, and a little dangerous for your fee.
"""


def check_entry(text):
    # The gate takes 1 to 1000 characters of real text. Fail loudly here
    # rather than ship an entry the scorer would refuse.
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 1000:
        raise ValueError(f"entry is {len(text)} characters, over the 1000 cap")
    return text


def write_entry():
    text = check_entry(ENTRY)
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    written = []
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            written.append(path)
        except OSError:
            continue
    return written


if __name__ == "__main__":
    done = write_entry()
    if not done:
        raise SystemExit("could not write entry.txt anywhere")
    print("wrote", ", ".join(done))
