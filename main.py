#!/usr/bin/env python3
"""Copy picture.png to the output directory as entry.png.

The picture shows a grandpa napping through his own birthday surprise.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "picture.png"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"Wrote {destination}")


if __name__ == "__main__":
    main()
