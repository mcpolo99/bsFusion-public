"""Where the brand's generated images go, and the compression every one of them gets.

Every image is an SVG; a PNG is made only where its consumer takes no SVG (iOS home-screen icon, Autodesk App Store).
Only the images the site shows are committed (assets/images/brand); the rest - the logo set, the icons, the add-in's
view icons - is built into build/brand (git-ignored), one folder per kind. Previews go to .temp/brand (git-ignored).
Every SVG is written with its numbers rounded, every PNG as a palette PNG.
"""
import io
import re
from pathlib import Path

import resvg_py
from PIL import Image

REPOSITORY = Path(__file__).resolve().parents[2]
WEB_IMAGES = REPOSITORY / "assets" / "images" / "brand"
BUILD = REPOSITORY / "build" / "brand"
PREVIEWS = REPOSITORY / ".temp" / "brand"

SVG = "svg"
PNG = "png"
SVG_DECIMALS = 2
PALETTE_COLORS = 256
DECIMAL_NUMBER = re.compile(r"-?\d+\.\d+")
SPACE_BETWEEN_TAGS = re.compile(r">\s+<")
ROOT_SIZE = re.compile(r'width="[^"]*" height="[^"]*"')


def _rounded(match):
    text = f"{float(match.group()):.{SVG_DECIMALS}f}".rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


def compact_svg(markup):
    """The SVG with every number rounded and no whitespace between its tags."""
    return SPACE_BETWEEN_TAGS.sub("><", DECIMAL_NUMBER.sub(_rounded, markup)).strip() + "\n"


def compressed_png(png):
    """The PNG re-encoded as a 256-color palette PNG (flat brand colors: no visible change)."""
    image = Image.open(io.BytesIO(png)).convert("RGBA")
    palette = image.quantize(colors=PALETTE_COLORS, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    out = io.BytesIO()
    palette.save(out, "PNG", optimize=True)
    return out.getvalue()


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


def write_compacted_copy(source, target):
    """The image copied, compacted again on the way: an SVG with its numbers rounded, a PNG as a palette PNG."""
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.suffix == f".{SVG}":
        write_svg(source.read_text(encoding="utf-8"), target)
        return
    target.write_bytes(compressed_png(source.read_bytes()))


def write_preview(name, html):
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    target = PREVIEWS / name
    target.write_text(html, encoding="utf-8", newline="\n")
    return target
