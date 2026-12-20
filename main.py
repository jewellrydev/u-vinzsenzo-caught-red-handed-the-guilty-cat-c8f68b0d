#!/usr/bin/env python3
"""Caught Red-Handed: The Guilty Cat.

Copies the pre-rendered artwork (art.png, drawn at build time) to
/output/entry.png. Standard library only, so it runs in the grader
sandbox with no third-party packages.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art.png")
DST = "/output/entry.png"


def main():
    # The cat denies everything; the program just delivers the evidence.
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    assert os.path.getsize(DST) == os.path.getsize(SRC)


if __name__ == "__main__":
    main()
