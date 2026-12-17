"""Entry for Deny Everything: The Golden Retriever Sofa Cushion Contest on make.fun.

The entry image is a golden-cream fabric sofa cushion shaped exactly like a
golden retriever curled up asleep — stitched seams, piping and a subtle
zipper prove it is a cushion, not a dog. No real animal, person, text or
watermark appears in the image.
"""
import os
import shutil


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    assert os.path.isfile(src), "entry.jpg must exist"
    assert os.path.getsize(src) <= 1024 * 1024, "entry.jpg must be at most 1 MiB"
    with open(src, "rb") as fh:
        assert fh.read(3) == b"\xff\xd8\xff", "entry.jpg must be a JPEG"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
