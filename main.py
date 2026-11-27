"""News-image entry: sum up 27 November 2026's world news in one image.

The day's biggest story: a powerful Thanksgiving storm delayed the 100th
Macy's Thanksgiving Day Parade in New York. The chosen image is a
photorealistic news photo of the parade's balloon handlers in yellow rain
ponchos leaning into their ropes, holding a giant balloon low against the
storm wind over Manhattan.

This program deterministically copies the bundled image to the output path.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(SRC, "rb") as f:
        data = f.read()
    with open(OUT, "wb") as f:
        f.write(data)
    # Read the output back and verify it matches the entry image exactly.
    with open(OUT, "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError("output image does not match entry image")


if __name__ == "__main__":
    main()
