"""Crops the Features page's screenshots from their raw captures and writes them into assets/images/features, always
compressed (a WebP at most image_compression.PHOTO_MAX_WIDTH wide).

    python scripts/site/publish_screenshots.py <folder of the raw captures>

The raw captures (full-screen PNGs) are never committed; their folder is given each run.
"""
import io
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from image_compression import WEBP, compressed_photo  # noqa: E402

REPOSITORY = Path(__file__).resolve().parents[2]
FEATURE_IMAGES = REPOSITORY / "assets" / "images" / "features"
WHOLE_CAPTURE = None

# name: (raw capture, crop box (left, top, right, bottom) in the capture's pixels, or WHOLE_CAPTURE)
SCREENSHOTS = {
    "bsfusion-toolbar": ("overview-bsFusion-toolbar.png", (1160, 58, 1880, 140)),
    "addins-menu": ("overview-add-ins-dropdown.png", (300, 40, 990, 360)),
    "worktable-tooling": ("overview-worktable-tooling.png", WHOLE_CAPTURE),
}


def cropped_png(capture, box):
    image = Image.open(capture)
    if box is not WHOLE_CAPTURE:
        image = image.crop(box)
    out = io.BytesIO()
    image.save(out, "PNG")
    return out.getvalue()


def main(raw_captures):
    FEATURE_IMAGES.mkdir(parents=True, exist_ok=True)
    for name, (capture, box) in SCREENSHOTS.items():
        target = FEATURE_IMAGES / f"{name}.{WEBP}"
        target.write_bytes(compressed_photo(cropped_png(Path(raw_captures) / capture, box)))
        print(f"{target.stat().st_size:>7} bytes  {target}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: publish_screenshots.py <folder of the raw captures>")
    main(sys.argv[1])
