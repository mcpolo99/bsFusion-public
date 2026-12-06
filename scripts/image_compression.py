"""The compression every image of the site gets, always - no image is ever committed as it is.

An SVG has its numbers rounded and the whitespace between its tags stripped, a PNG becomes a palette PNG, a photo or
screenshot (JPEG, WebP, a PNG screenshot) a WebP at most PHOTO_MAX_WIDTH wide. Any other format is refused.
"""
import io
import re

from PIL import Image

SVG = "svg"
PNG = "png"
WEBP = "webp"
PHOTO_SUFFIXES = (".jpg", ".jpeg", ".webp")
PHOTO_MAX_WIDTH = 1600
PHOTO_QUALITY = 82
SVG_DECIMALS = 2
PALETTE_COLORS = 256
DECIMAL_NUMBER = re.compile(r"-?\d+\.\d+")
SPACE_BETWEEN_TAGS = re.compile(r">\s+<")
LINE_END = "\n"


def _rounded(match):
    text = f"{float(match.group()):.{SVG_DECIMALS}f}".rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


def compact_svg(markup):
    """The SVG with every number rounded and no whitespace between its tags."""
    return SPACE_BETWEEN_TAGS.sub("><", DECIMAL_NUMBER.sub(_rounded, markup)).strip() + LINE_END


def compressed_png(png):
    """The PNG re-encoded as a 256-color palette PNG (flat brand colors: no visible change)."""
    image = Image.open(io.BytesIO(png)).convert("RGBA")
    palette = image.quantize(colors=PALETTE_COLORS, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    out = io.BytesIO()
    palette.save(out, "PNG", optimize=True)
    return out.getvalue()


def compressed_photo(photo):
    """The photo or screenshot as a WebP, scaled down to PHOTO_MAX_WIDTH when wider."""
    image = Image.open(io.BytesIO(photo)).convert("RGB")
    if image.width > PHOTO_MAX_WIDTH:
        image = image.resize((PHOTO_MAX_WIDTH, round(image.height * PHOTO_MAX_WIDTH / image.width)), Image.LANCZOS)
    out = io.BytesIO()
    image.save(out, "WEBP", quality=PHOTO_QUALITY, method=6)
    return out.getvalue()


def write_compacted_copy(source, target):
    """The image copied, always compressed on the way (see the module docstring); returns where it was written - a
    photo's target becomes .webp. A format it cannot compress is refused, never copied as it is."""
    target.parent.mkdir(parents=True, exist_ok=True)
    suffix = source.suffix.lower()
    if suffix == f".{SVG}":
        target.write_text(compact_svg(source.read_text(encoding="utf-8")), encoding="utf-8", newline=LINE_END)
        return target
    if suffix == f".{PNG}":
        target.write_bytes(compressed_png(source.read_bytes()))
        return target
    if suffix in PHOTO_SUFFIXES:
        target = target.with_suffix(f".{WEBP}")
        target.write_bytes(compressed_photo(source.read_bytes()))
        return target
    raise ValueError(f"{source.name}: no compression for {suffix} images - not copied")
