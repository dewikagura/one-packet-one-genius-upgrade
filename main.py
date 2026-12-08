#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- make.fun bounty entry.

Writes a single vivid sentence (180 characters at most) naming the one
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl. Deterministic: no input, no network, no clock, no randomness.
"""

import os

ENTRY = "Swirl 30 g mentaiko and 15 g cold butter through the hot noodles: the roe pops, the broth turns coral-pink and briny, and the packet just became mentaiko spaghetti."

def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
