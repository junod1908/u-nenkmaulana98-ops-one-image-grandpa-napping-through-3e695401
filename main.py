"""Birthday ambush, hushed edition.

The bundled picture is the whole entry; this program simply
delivers it to the output folder the harness expects.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
LIMIT = 1_048_576


def deliver() -> Path:
    assert PICTURE.is_file(), PICTURE
    assert PICTURE.stat().st_size <= LIMIT, PICTURE.stat().st_size
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    return target


if __name__ == "__main__":
    print(deliver())
