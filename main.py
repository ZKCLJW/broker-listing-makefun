#!/usr/bin/env python3
"""Sell the Unsellable: The Broker-Speak Listing Contest.

Writes one 100-130 word real-estate listing to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only;
no network; deterministic.
"""

import os

LISTING = (
    "$1,385,000 | 4 BD | 3 BA | The Lantern House on Wren Hollow Lane\n"
    "\n"
    "A rare hillside retreat where every room enjoys its own gentle gradient "
    "and the light never sits still. Sun-drenched, breeze-kissed, and full of "
    "character, this one-of-a-kind home rewards the buyer who sees potential "
    "where others see a floor plan with opinions.\n"
    "\n"
    "Three key features: (1) open-concept living with panoramic tilt; "
    "(2) a finished basement with its own ambient hum; "
    "(3) a roofline that keeps the sky in conversation.\n"
    "\n"
    "Book your private viewing today. Homes with this much personality never "
    "wait, and neither should you.\n"
    "\n"
    "Disclosure: the home settles continuously toward the creek, and the "
    "basement hum, the sloping floors, and the open roofline are all "
    "expressions of that settlement.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LISTING)


if __name__ == "__main__":
    main()
