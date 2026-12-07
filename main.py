"""Copy the Bitcoin Christmas Day forecast entry to /output/entry.txt.

Reads entry.txt from this script's directory and writes its exact
contents to /output/entry.txt, creating /output if needed, then reads
the output back and fails loudly if it differs from the source.
Deterministic, no network access, no extra output files.
"""

import os

ENTRY_NAME = "entry.txt"
OUTPUT_PATH = "/output/entry.txt"


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(script_dir, ENTRY_NAME)

    with open(entry_path, "r", encoding="utf-8") as handle:
        content = handle.read()

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(content)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != content:
        raise SystemExit("verification failed: /output/entry.txt differs from entry.txt")


if __name__ == "__main__":
    main()
