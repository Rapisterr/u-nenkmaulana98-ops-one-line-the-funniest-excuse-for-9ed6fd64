"""One Line: The Funniest Excuse for Being Late.

Writes the excuse to /output/entry.txt and prints it.
"""

import os

LINE = (
    "I was held at the pharmacy because my prescription bag "
    "contained someone else's dentures and we had to do a lineup."
)


def main():
    # The gate reads /output/entry.txt: exactly one line, UTF-8.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
