"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line to /output/entry.txt: a tired wallet reviews the
owner who keeps emptying it. The wallet pays monthly for a
meditation app unopened since spring, so his inner peace sits on
the wallet's tab -- and the wallet is the one stressed.
"""

import os

ENTRY = "One star: I pay monthly for a meditation app he hasn't opened since spring — his inner peace is on my tab, and I'm the one stressed."


def output_path():
    """Return the grader's output path, falling back to a local folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 199 non-whitespace characters")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
