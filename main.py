"""Writes the self-incriminating bug-report subject line (max 200 chars) to /output/entry.txt."""

import os

LINE = "App won't launch since I uninstalled it to fix it not launching"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
