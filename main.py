#!/usr/bin/env python3
"""Dhaka on Edge -- THE WORLD TODAY, Friday 27 November 2026.

Entry for make.fun news-image-20261127. The newspaper image is drawn
in advance (pure PIL, from the verified stories in the brief) and shipped
in this repository as entry.png. This program only copies that file to
the output directory, so both runs write identical bytes.

Standard library only, no network.
"""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing shipped image: {source}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # A plain byte copy: no timestamps or metadata leak into the output,
    # so repeated runs are byte-identical.
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
