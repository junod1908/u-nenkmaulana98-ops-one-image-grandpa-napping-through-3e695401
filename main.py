"""Quietly hand over the birthday picture.

Grandpa never wakes; the harness still receives entry.png
in whichever output folder it configured.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
MAX_BYTES = 1_048_576


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(SOURCE)
    if SOURCE.stat().st_size > MAX_BYTES:
        raise ValueError("entry.png exceeds the size cap")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, destination / "entry.png")
    print(destination / "entry.png")


if __name__ == "__main__":
    main()
