#!/usr/bin/env python3
"""The Printer Excuse Open — writes one excuse line to /output/entry.txt."""

import os

LINE = "My printer only breaks when something is due — it obviously checks my calendar first."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
