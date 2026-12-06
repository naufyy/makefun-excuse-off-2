"""Entry for The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse line (at most 180 characters) to /output/entry.txt,
chosen by a candidate tournament: a bot blaming a migration for
breaking production, deadpan and unbothered. The text is fixed: the
program writes the same line on every run.
"""

import os

TEXT = "The migration renamed the users table to users_final_v2. It is final. There is no users table any more."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
