"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Writes the single entry line (UTF-8, 1-280 characters) to
/output/entry.txt, creating parent directories as needed.
Standard library only.
"""

import os

LINE = "Collective bargaining failed when your only offer was five more minutes, so the nightstand local voted unanimously to let you explain yourself to your boss."


def main():
    assert 1 <= len(LINE) <= 280, f"entry line is {len(LINE)} chars, must be 1-280"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
