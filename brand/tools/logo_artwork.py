"""The bsFusion logo artwork (the isometric machine, in Polos AB's style) and its preview page.

    python logo_artwork.py <folder>     writes preview.html (the chosen set, in use) into <folder>
"""
import sys
from pathlib import Path

INK = "#1a1a1a"
SLATE = "#263238"
SLATE_LIGHT = "#37474f"
ORANGE = "#ff7043"
WOOD = "#d9a066"
WHITE = "#ffffff"
FONT = "Nunito, 'Segoe UI', Arial, sans-serif"


def machine_color():
    return f'''<rect width="64" height="64" rx="14" fill="{SLATE}"/>
<path d="M8 40 L32 52 L56 40 L32 28 Z" fill="{SLATE_LIGHT}" stroke="{WHITE}" stroke-width="1.4" stroke-linejoin="round"/>
<path d="M17 40 L32 47.5 L47 40 L32 32.5 Z" fill="{WOOD}"/>
<path d="M14 26 V40 M40 13 V27" stroke="{WHITE}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M14 26 L40 13" stroke="{WHITE}" stroke-width="5" stroke-linecap="round"/>
<path d="M24 20 L32 16 V27 L24 31 Z" fill="{ORANGE}"/>
<path d="M28 29 V35" stroke="{WHITE}" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="28" cy="38.5" r="1.8" fill="{ORANGE}"/>'''


def machine_lineart(ink, paper):
    """The machine as Polos AB draws: one ink, rounded strokes, no tile."""
    return f'''<g fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
<path d="M6 42 L32 55 L58 42 L32 29 Z" fill="{paper}"/>
<path d="M17 42 L32 49.5 L47 42 L32 34.5 Z"/>
<path d="M22 41 L32 46 M27 38.5 L37 43.5" stroke-width="1.6"/>
<path d="M12 27 V42 M40 13 V28"/>
<path d="M12 27 L40 13" stroke-width="5"/>
<path d="M23 21 L32 16.5 V28 L23 32.5 Z" fill="{paper}"/>
<path d="M27.5 30.5 V37"/>
</g>
<circle cx="27.5" cy="40" r="2.6" fill="{ORANGE}"/>'''


def machine_favicon():
    """Fewer, bolder parts so it still reads at 16 px."""
    return f'''<rect width="64" height="64" rx="14" fill="{SLATE}"/>
<path d="M6 42 L32 55 L58 42 L32 29 Z" fill="{WOOD}"/>
<path d="M12 40 V26 L42 11 V25" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M22 21 L33 15.5 V30 L22 35.5 Z" fill="{ORANGE}"/>
<path d="M27.5 34 V41" stroke="{WHITE}" stroke-width="4" stroke-linecap="round"/>'''


def svg(body, view_box, width, height):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view_box}" width="{width}" height="{height}">\n{body}\n</svg>\n'


def wordmark(x, text_color, publisher_color):
    return f'''<text x="{x}" y="44" font-family="{FONT}" font-weight="900" font-size="40" fill="{text_color}" letter-spacing="0.5">bs<tspan fill="{ORANGE}">Fusion</tspan></text>
<text x="{x + 2}" y="66" font-family="{FONT}" font-weight="900" font-size="13" fill="{publisher_color}" letter-spacing="1.5">BY POLOS &lt;AB/&gt;</text>'''


VARIANTS = {
    "h1-color-logo-light": svg(f'<g transform="translate(4 6)">{machine_color()}</g>' + wordmark(84, INK, "#6b6b6b"), "0 0 320 76", 320, 76),
    "h1-color-logo-dark": svg(f'<g transform="translate(4 6)">{machine_color()}</g>' + wordmark(84, WHITE, "#b0b0b0"), "0 0 320 76", 320, 76),
    "h2-lineart-logo-light": svg(f'<g transform="translate(4 6)">{machine_lineart(INK, WHITE)}</g>' + wordmark(84, INK, "#6b6b6b"), "0 0 320 76", 320, 76),
    "h2-lineart-logo-dark": svg(f'<g transform="translate(4 6)">{machine_lineart(WHITE, "#252a34")}</g>' + wordmark(84, WHITE, "#b0b0b0"), "0 0 320 76", 320, 76),
    "h1-color-icon": svg(machine_color(), "0 0 64 64", 64, 64),
    "h2-lineart-icon": svg(machine_lineart(INK, WHITE), "0 0 64 64", 64, 64),
    "h3-favicon": svg(machine_favicon(), "0 0 64 64", 64, 64),
}


def inline(name, width=None):
    """The SVG itself in the page (not an <img>), so the page's Nunito web font applies to its text."""
    markup = VARIANTS[name]
    if width:
        markup = markup.replace("<svg ", f'<svg style="width:{width}px;height:auto" ', 1)
    return markup


def preview():
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>bsFusion - chosen logo set</title>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@900&display=swap" rel="stylesheet">
<style>
body {{ font-family: Segoe UI, Arial, sans-serif; margin: 24px; background: #f3f4f6; color: #222; }}
section {{ background: #fff; border-radius: 10px; padding: 16px; margin-bottom: 16px; }}
h2 {{ margin: 0 0 4px; font-size: 18px; }} p {{ margin: 0 0 12px; color: #555; }}
.row {{ display: flex; gap: 14px; flex-wrap: wrap; align-items: center; }}
.tile {{ border-radius: 8px; padding: 14px; display: flex; gap: 16px; align-items: center; }}
.light {{ background: #fff; border: 1px solid #ddd; }} .dark {{ background: #252a34; }} .tab {{ background: #dee1e6; }}
.fake-tab {{ background: #fff; border-radius: 8px 8px 0 0; padding: 8px 14px; display: flex; gap: 8px; align-items: center; font-size: 13px; }}
.masthead {{ display: flex; align-items: center; justify-content: space-between; padding: 10px 20px; border-radius: 8px; }}
.masthead nav {{ display: flex; gap: 22px; font-size: 16px; }}
.masthead.light {{ color: #222; }} .masthead.dark {{ color: #eee; }}
.store {{ display: flex; gap: 14px; align-items: center; border: 1px solid #ddd; border-radius: 8px; padding: 14px; width: 420px; }}
.store b {{ font-size: 16px; }} .store small {{ color: #666; display: block; }}
.label {{ font-size: 12px; color: #777; text-align: center; margin-top: 4px; }}
</style></head><body>
<h1>bsFusion - the chosen logo set</h1>
<p>Product logo h1 (color), favicon h3, one-color h2. Text in Nunito 900, as in the Polos AB logo.</p>

<section><h2>Product logo (h1 color)</h2><p>Site header, About view, App Store listing.</p>
<div class="row"><div class="tile light">{inline("h1-color-logo-light")}</div><div class="tile dark">{inline("h1-color-logo-dark")}</div></div></section>

<section><h2>On the site</h2><p>The navigation bar with the logo, light and dark mode.</p>
<div class="masthead light">{inline("h1-color-logo-light", 220)}<nav><span>Features</span><span>Support</span><span>Changelog</span><span>Issue rules</span><span>Terms</span></nav></div><br>
<div class="masthead dark">{inline("h1-color-logo-dark", 220)}<nav><span>Features</span><span>Support</span><span>Changelog</span><span>Issue rules</span><span>Terms</span></nav></div></section>

<section><h2>App Store and add-in icon (h1 icon)</h2><p>120 x 120 for the App Store; the add-in's own icon sizes.</p>
<div class="row">
<div><div class="tile light">{inline("h1-color-icon", 120)}</div><div class="label">120 px - App Store</div></div>
<div><div class="tile light">{inline("h1-color-icon", 64)}</div><div class="label">64 px</div></div>
<div><div class="tile light">{inline("h1-color-icon", 32)}</div><div class="label">32 px</div></div>
<div class="store">{inline("h1-color-icon", 64)}<div><b>bsFusion</b><small>Polos AB - Autodesk Fusion add-in</small><small>For business customers only</small></div></div>
</div></section>

<section><h2>Favicon (h3)</h2><p>Browser tab and bookmarks: fewer, bolder parts so it reads at 16 px.</p>
<div class="row">
<div><div class="tile light">{inline("h3-favicon", 48)}</div><div class="label">48 px</div></div>
<div><div class="tile light">{inline("h3-favicon", 32)}</div><div class="label">32 px</div></div>
<div><div class="tile light">{inline("h3-favicon", 16)}</div><div class="label">16 px</div></div>
<div class="tile tab"><span class="fake-tab">{inline("h3-favicon", 16)} bsFusion</span><span class="fake-tab" style="opacity:.6">Other tab</span></div>
</div></section>

<section><h2>One color (h2 line art)</h2><p>Print, documents and Polos AB material, matching the company logo's line style.</p>
<div class="row"><div class="tile light">{inline("h2-lineart-logo-light")}</div><div class="tile dark">{inline("h2-lineart-logo-dark")}</div>
<div class="tile light">{inline("h2-lineart-icon", 64)}</div></div></section>
</body></html>
'''


def main(out_dir):
    (Path(out_dir) / "preview.html").write_text(preview(), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
