#!/usr/bin/env python3
"""Writes one programmer joke to /output/entry.txt."""

import os

JOKE = "The bug only reproduced in production, so I renamed production to staging and marked the ticket 'cannot reproduce'."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
