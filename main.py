#!/usr/bin/env python3
"""Serve the pre-rendered digest page (40 stories) to the harness.

The image was drawn locally by draw.py and committed as entry.png;
this entrypoint only hands it over, using nothing but the standard
library.
"""
import os
import shutil
from pathlib import Path


def main():
    src = Path(__file__).resolve().with_name("entry.png")
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest_dir / "entry.png")


if __name__ == "__main__":
    main()
