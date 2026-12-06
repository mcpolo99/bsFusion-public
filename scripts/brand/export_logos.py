"""Exports the bsFusion logo set (the text as outlines, Nunito 900), compressed.

    pip install -r requirements.txt
    python export_logos.py <Nunito[wght].ttf>

The site's own images go to assets/images/brand (committed): icon/icon.svg (the site header) and favicon/ (favicon.svg,
favicon.ico, apple-touch-icon.png). Everything else goes to build/brand (git-ignored): logo/, icon/ and favicon/, each
with svg/ and one folder per PNG width.

Nunito (SIL Open Font License): https://github.com/google/fonts/tree/main/ofl/nunito
"""
import io
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import logo_artwork as concept  # noqa: E402
from brand_output import WEB_IMAGES, rendered_png, write_kind, write_svg  # noqa: E402

BLACK_WEIGHT = 900
ICON_SIZES = (16, 32, 48, 64, 128, 256, 512)
FAVICON_SIZES = (16, 32, 48)
APP_STORE_ICON = 120
APPLE_TOUCH_ICON = 180


class OutlinedText:
    def __init__(self, font_file):
        variable_font = TTFont(font_file)
        self.font = instantiateVariableFont(variable_font, {"wght": BLACK_WEIGHT})
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.units = self.font["head"].unitsPerEm

    def width(self, runs, size, letter_spacing):
        """The set width of runs: what centering them needs."""
        scale = size / self.units
        characters = "".join(text for text, _ in runs)
        advances = sum(self.glyphs[self.cmap[ord(char)]].width * scale for char in characters)
        return advances + letter_spacing * (len(characters) - 1)

    def path(self, runs, x, baseline, size, letter_spacing):
        """runs: (text, fill) pairs set one after another; returns SVG <path> elements."""
        scale = size / self.units
        elements = []
        for text, fill in runs:
            pen = SVGPathPen(self.glyphs)
            for char in text:
                glyph_name = self.cmap[ord(char)]
                self.glyphs[glyph_name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, baseline)))
                x += self.glyphs[glyph_name].width * scale + letter_spacing
            elements.append(f'<path d="{pen.getCommands()}" fill="{fill}"/>')
        return "\n".join(elements)


def logo(text, machine, name_color, publisher_color):
    wordmark = text.path([("bs", name_color), ("Fusion", concept.ORANGE)], 84, 44, 40, 0.5)
    publisher = text.path([("BY POLOS <AB/>", publisher_color)], 86, 66, 13, 1.5)
    return concept.svg(f'<g transform="translate(4 6)">{machine}</g>\n{wordmark}\n{publisher}', "0 0 320 76", 320, 76)


STACKED_SIZE = 256  # the stacked logo's square: the machine above, the name and the publisher under it
STACKED_PNG_SIZES = (512, 1024)


def centered(text, runs, baseline, size, letter_spacing):
    left = (STACKED_SIZE - text.width(runs, size, letter_spacing)) / 2
    return text.path(runs, left, baseline, size, letter_spacing)


def stacked_logo(text, background, name_color, publisher_color):
    """The machine with the name under it, for the App Store bundle page; background None: transparent."""
    machine = concept.machine_color().split("\n", 1)[1]  # the machine without its own tile
    if not background:  # on a light page its white frame is drawn in the name's ink, or it vanishes
        machine = machine.replace(concept.WHITE, name_color)
    tile = f'<rect width="{STACKED_SIZE}" height="{STACKED_SIZE}" rx="40" fill="{background}"/>' if background else ""
    name = centered(text, [("bs", name_color), ("Fusion", concept.ORANGE)], 206, 50, 0.5)
    publisher = centered(text, [("BY POLOS <AB/>", publisher_color)], 236, 15, 1.5)
    body = f'{tile}\n<g transform="translate(48 8) scale(2.5)">{machine}</g>\n{name}\n{publisher}'
    return concept.svg(body, f"0 0 {STACKED_SIZE} {STACKED_SIZE}", STACKED_SIZE, STACKED_SIZE)


LOGO_WIDTH = 640
FAVICON = "favicon"
APPLE_TOUCH = "apple-touch-icon"


def logo_svgs(text):
    machine_on_light = concept.machine_lineart(concept.INK, concept.WHITE)
    machine_on_dark = concept.machine_lineart(concept.WHITE, "#252a34")
    return {
        "logo-light": logo(text, concept.machine_color(), concept.INK, "#6b6b6b"),
        "logo-dark": logo(text, concept.machine_color(), concept.WHITE, "#b0b0b0"),
        "logo-lineart-light": logo(text, machine_on_light, concept.INK, "#6b6b6b"),
        "logo-lineart-dark": logo(text, machine_on_dark, concept.WHITE, "#b0b0b0"),
        "logo-stacked": stacked_logo(text, concept.SLATE, concept.WHITE, "#b0b0b0"),
        "logo-stacked-light": stacked_logo(text, None, concept.INK, "#6b6b6b"),
    }


ICON_SVGS = {"icon": concept.VARIANTS["h1-color-icon"], "icon-lineart": concept.VARIANTS["h2-lineart-icon"]}
FAVICON_SVG = concept.VARIANTS["h3-favicon"]


def favicon_ico():
    images = [Image.open(io.BytesIO(rendered_png(FAVICON_SVG, size))) for size in FAVICON_SIZES]
    out = io.BytesIO()
    images[-1].save(out, "ICO", sizes=[(size, size) for size in FAVICON_SIZES], append_images=images[:-1])
    return out.getvalue()


def write_web_images():
    """The images the site shows: its header icon and its favicons."""
    write_svg(ICON_SVGS["icon"], WEB_IMAGES / "icon" / "icon.svg")
    favicons = WEB_IMAGES / FAVICON
    write_svg(FAVICON_SVG, favicons / f"{FAVICON}.svg")
    (favicons / f"{FAVICON}.ico").write_bytes(favicon_ico())
    (favicons / f"{APPLE_TOUCH}.png").write_bytes(rendered_png(FAVICON_SVG, APPLE_TOUCH_ICON))


def write_build_images(text):
    logos = logo_svgs(text)
    stacked = {name: STACKED_PNG_SIZES for name in logos if name.startswith("logo-stacked")}
    write_kind("logo", logos, {name: stacked.get(name, (LOGO_WIDTH,)) for name in logos})
    write_kind("icon", ICON_SVGS, {"icon": (*ICON_SIZES, APP_STORE_ICON)})
    write_kind(FAVICON, {FAVICON: FAVICON_SVG}, {FAVICON: (*FAVICON_SIZES, APPLE_TOUCH_ICON)})


def main(font_file):
    write_web_images()
    write_build_images(OutlinedText(font_file))


if __name__ == "__main__":
    main(sys.argv[1])
