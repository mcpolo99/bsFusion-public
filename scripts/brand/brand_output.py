"""Where the brand's generated images go, and the compression every one of them gets.

Only the images the site shows are committed (assets/images/brand). Everything else - the logo set, the icon sizes,
the add-in's view icons - is built into build/brand (git-ignored), one folder per kind: svg/ and one folder per size.
Previews go to .temp/brand (git-ignored). Every SVG is written with its numbers rounded, every PNG as a palette PNG.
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

SVG_FOLDER = "svg"
SVG_DECIMALS = 2
PALETTE_COLORS = 256
DECIMAL_NUMBER = re.compile(r"-?\d+\.\d+")
SPACE_BETWEEN_TAGS = re.compile(r">\s+<")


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


def write_kind(kind, svgs, widths):
    """A kind's build folder: build/brand/<kind>/svg/<name>.svg, and build/brand/<kind>/<width>/<name>.png for every
    width a name has in widths ({name: [width, ...]})."""
    folder = BUILD / kind
    for name, markup in svgs.items():
        write_svg(markup, folder / SVG_FOLDER / f"{name}.svg")
        for width in widths.get(name, ()):
            write_png(markup, width, folder / str(width) / f"{name}.png")


def write_preview(name, html):
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    target = PREVIEWS / name
    target.write_text(html, encoding="utf-8", newline="\n")
    return target
