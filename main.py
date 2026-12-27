"""The Night-Shift Bulb Change.

A lone penguin keeper, up on wobbly crates in his nightcap, wrestles a
lightbulb bigger than his whole body into the top of his tiny lighthouse
so the lamp stays lit for the sleepy boats below. The joke is the scale:
the smallest keeper on the coast doing the biggest bulb change of his
life, one foot already slipping, while three drowsy little boats wait
in the warm beam he is working so hard to keep shining for them.

This program simply copies the finished picture, entry.png, which sits
beside this file in the repository, into the output directory the
grader provides, under the exact name the gate expects.
"""

import os
import shutil
from pathlib import Path


def deliver_picture() -> Path:
    """Copy the keeper's picture out, exactly as the gate wants it."""
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"missing picture beside main.py: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    return destination


def main() -> None:
    deliver_picture()


if __name__ == "__main__":
    main()
