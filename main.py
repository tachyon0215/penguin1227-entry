"""One Image: The Penguin on the Night Shift at the Tiny Lighthouse.

The keeper pedals a tiny generator bicycle wired up the tower to the
lamp — he is the power station — so the sleepy boats can drift home
in his beam while his coffee goes cold beside the spare bulb.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(os.path.join(here, "entry.png"), dst)
    size = os.path.getsize(dst)
    assert 0 < size <= 1_048_576, size
    print("wrote", dst, size)


if __name__ == "__main__":
    main()
