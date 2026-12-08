#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Fry the dry noodle cake in sesame oil until its edges crisp, blister "
    "and turn gold, then drown it in steaming broth so crunch meets silk in "
    "one spoonful."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
