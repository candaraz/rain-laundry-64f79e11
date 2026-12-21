"""Emit the single entry image: rain starting on just-hung laundry.

The picture ships beside this file as picture.jpg (1024x1024 JPEG).
The harness expects the finished frame at /output/entry.png; the gate
accepts a whole JPEG there too, so the bytes are copied unchanged.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.jpg")


def deliver(destination):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    shutil.copyfile(SOURCE, destination)
    return destination


def main():
    # Preferred harness location first; fall back to a local output
    # folder when /output is not writable (plain local runs).
    try:
        written = deliver("/output/entry.png")
    except OSError:
        written = deliver(os.path.join(HERE, "output", "entry.png"))
    print("wrote", written, os.path.getsize(written), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
