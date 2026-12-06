"""Where the brand's generated images go, and the compression every one of them gets.

Every image is an SVG; a PNG is made only where its consumer takes no SVG (iOS home-screen icon, Autodesk App Store).
Only the images the site shows are committed (assets/images/brand); the rest - the logo set, the icons, the add-in's
view icons - is built into build/brand (git-ignored), one folder per kind. Previews go to .temp/brand (git-ignored).
Every image is compressed, always (scripts/image_compression.py).
"""
import re
import sys
from pathlib import Path

import resvg_py

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from image_compression import PNG, SVG, compact_svg, compressed_png, write_compacted_copy  # noqa: E402,F401

REPOSITORY = Path(__file__).resolve().parents[2]
WEB_IMAGES = REPOSITORY / "assets" / "images" / "brand"
BUILD = REPOSITORY / "build" / "brand"
PREVIEWS = REPOSITORY / ".temp" / "brand"

ROOT_SIZE = re.compile(r'width="[^"]*" height="[^"]*"')


def rendered_png(svg_markup, width):
    return compressed_png(bytes(resvg_py.svg_to_bytes(svg_string=svg_markup, width=width)))


def write_svg(svg_markup, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compact_svg(svg_markup), encoding="utf-8", newline="\n")


def write_png(svg_markup, width, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(rendered_png(svg_markup, width))


def sized(name, size, extension):
    """A file name with its size: icon-64.svg, apple-touch-icon-180.png."""
    return f"{name}-{size}.{extension}"


def svg_at_size(svg_markup, size):
    """The square SVG drawn at size x size (its viewBox unchanged)."""
    return ROOT_SIZE.sub(f'width="{size}" height="{size}"', svg_markup, count=1)


def write_preview(name, html):
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    target = PREVIEWS / name
    target.write_text(html, encoding="utf-8", newline="\n")
    return target
