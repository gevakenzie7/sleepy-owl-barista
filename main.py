"""The Heart Is Sleepy Too.

Brewed to Perfection: A Sleepy Owl Barista's First Latte Art, make.fun
$2.01 across 5 places. One close-up gag fills the frame: a tiny owl in a
morning cafe apron, one eye shut and the other half open, feathers in
bedhead disarray, pouring steamed milk into a ceramic mug. The latte
heart came out lopsided, one lobe swollen and its tip bent sideways, as
if the heart itself had not woken up yet. That crooked heart is the
payoff, so nothing else in the picture competes with it.

This program checks the finished 1024x1024 JPEG beside it against the
kit gate (a whole JPEG, at most 1 MiB) and writes it to the graded
output path, /output/entry.png.
"""

import os

MAX_BYTES = 1024 * 1024
OUTPUT_PATH = "/output/entry.png"


def read_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.jpg"), "rb") as handle:
        data = handle.read()
    assert data[:2] == b"\xff\xd8", "entry.jpg does not start as a JPEG"
    assert 0 < len(data) <= MAX_BYTES, f"entry.jpg is {len(data)} bytes"
    return data


def main():
    payload = read_entry()
    assert len(payload) > 200_000, "picture is too thin to carry real detail"
    assert payload[-2:] == b"\xff\xd9", "entry.jpg has no JPEG end marker"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    print("wrote", OUTPUT_PATH, len(payload), "bytes")


if __name__ == "__main__":
    main()
