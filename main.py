#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
Deterministic, standard library only.
"""

import os

JOKE = "Our Wi-Fi password is taped under the router \u2014 the only way to steal it is to clean the house."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
