"""The add-in's view icons in the bsFusion brand (slate, steel, wood, orange) and the palettes' brand theme.

    python addin_icons.py ../addin-icons [<the add-in's icons folder>]

writes one SVG per view (its name the add-in's icon folder) and preview.html; with the add-in's icons folder the
preview also sets each icon beside the one it replaces.
"""
import sys
from pathlib import Path

SLATE = "#263238"
STEEL = "#607d8b"
STEEL_LIGHT = "#90a4ae"
ORANGE = "#ff7043"
WOOD = "#d9a066"
WOOD_DARK = "#b07a3f"
WHITE = "#ffffff"

VIEW_ICONS = {
    "Settings": ("Settings", f'''<path d="M32 6 l5 6 8-2 2 8 8 2-2 8 6 5-6 5 2 8-8 2-2 8-8-2-5 6-5-6-8 2-2-8-8-2 2-8-6-5 6-5-2-8 8-2 2-8 8 2z" fill="{STEEL}"/>
<circle cx="32" cy="32" r="12" fill="{WHITE}"/>
<path d="M22 36 L32 41 L42 36 L32 31 Z" fill="{WOOD}"/><path d="M26 33 L26 27 L36 22" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>'''),
    "WorktableTooling": ("Worktable tooling", f'''<rect x="4" y="4" width="56" height="56" rx="10" fill="{SLATE}"/>
<rect x="13" y="9" width="6" height="46" rx="3" fill="{STEEL_LIGHT}"/>
<rect x="29" y="9" width="6" height="46" rx="3" fill="{STEEL_LIGHT}"/>
<rect x="45" y="9" width="6" height="46" rx="3" fill="{STEEL_LIGHT}"/>
<g stroke="{SLATE}" stroke-width="2"><rect x="11" y="14" width="10" height="9" rx="2" fill="{ORANGE}"/><rect x="11" y="36" width="10" height="9" rx="2" fill="{WOOD}"/>
<rect x="27" y="22" width="10" height="9" rx="2" fill="{WOOD}"/><rect x="27" y="42" width="10" height="9" rx="2" fill="{ORANGE}"/>
<rect x="43" y="14" width="10" height="9" rx="2" fill="{WOOD}"/><rect x="43" y="34" width="10" height="9" rx="2" fill="{ORANGE}"/></g>'''),
    "MachineTooling": ("Machine tooling", f'''<rect x="4" y="4" width="56" height="56" rx="10" fill="{SLATE}"/>
<rect x="9" y="46" width="46" height="6" rx="3" fill="{STEEL}"/>
<circle cx="15" cy="49" r="3.4" fill="{STEEL_LIGHT}"/><circle cx="32" cy="49" r="3.4" fill="{STEEL_LIGHT}"/><circle cx="49" cy="49" r="3.4" fill="{STEEL_LIGHT}"/>
<path d="M11 42 V17 L17 11 H24 L26 15 L23 18 V24 A9 9 0 0 0 41 24 V18 L38 15 L40 11 H47 L53 17 V42 Z" fill="{STEEL_LIGHT}"/>
<path d="M11 36 H53 V42 H11 Z" fill="{STEEL}"/>
<circle cx="32" cy="24" r="7.5" fill="{ORANGE}"/><circle cx="32" cy="24" r="2.6" fill="{SLATE}"/>'''),
    "ToolLibrary": ("Tool library", f'''<rect x="6" y="50" width="52" height="7" rx="2" fill="{STEEL}"/>
<g><rect x="11" y="10" width="10" height="12" rx="2" fill="{STEEL_LIGHT}"/><path d="M12 22 H20 V44 L16 50 L12 44 Z" fill="{WOOD}"/><path d="M12 28 L20 25 M12 34 L20 31 M12 40 L20 37" stroke="{WOOD_DARK}" stroke-width="2"/></g>
<g><rect x="27" y="14" width="10" height="12" rx="2" fill="{STEEL_LIGHT}"/><path d="M28 26 H36 V50 H28 Z" fill="{ORANGE}"/><path d="M28 32 L36 29 M28 38 L36 35 M28 44 L36 41" stroke="#c2502c" stroke-width="2"/></g>
<g><rect x="43" y="18" width="10" height="12" rx="2" fill="{STEEL_LIGHT}"/><path d="M44 30 H52 V44 L48 50 L44 44 Z" fill="{WOOD}"/><path d="M44 36 L52 33 M44 42 L52 39" stroke="{WOOD_DARK}" stroke-width="2"/></g>'''),
    "Simulate": ("Simulate", f'''<path d="M4 38 L28 50 L52 38 L28 26 Z" fill="{STEEL}"/>
<path d="M13 38 L28 45.5 L43 38 L28 30.5 Z" fill="{WOOD}"/>
<path d="M10 24 V38 M36 11 V25" stroke="{STEEL_LIGHT}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M10 24 L36 11" stroke="{STEEL_LIGHT}" stroke-width="5" stroke-linecap="round"/>
<path d="M19 18 L27 14 V25 L19 29 Z" fill="{ORANGE}"/>
<circle cx="47" cy="47" r="14" fill="{ORANGE}" stroke="{WHITE}" stroke-width="2.5"/><path d="M42 39.5 L54 47 L42 54.5 Z" fill="{WHITE}"/>'''),
    "MachineData": ("Machine data", f'''<rect x="6" y="10" width="40" height="44" rx="3" fill="{WHITE}" stroke="{STEEL}" stroke-width="2.5"/>
<rect x="6" y="10" width="40" height="9" rx="3" fill="{STEEL}"/>
<path d="M6 28 H46 M6 37 H46 M6 46 H46 M20 19 V54" stroke="{STEEL_LIGHT}" stroke-width="2"/>
<g transform="translate(34 30)"><ellipse cx="12" cy="5" rx="12" ry="5" fill="{ORANGE}"/><path d="M0 5 V22 A12 5 0 0 0 24 22 V5" fill="{ORANGE}"/><path d="M0 11 A12 5 0 0 0 24 11 M0 17 A12 5 0 0 0 24 17" fill="none" stroke="{WHITE}" stroke-width="1.8"/></g>'''),
}

THEME_TODAY = {"--bg": "#2b2f36", "--panel": "#333840", "--field": "#22262c", "--line": "#474d56", "--fg": "#e6e6e6",
               "--dim": "#9aa3ad", "--accent": "#2d6cb3", "--sel": "#4fa3ff", "--ok": "#8fd18f", "--warn": "#f0c060",
               "--bad": "#ff6b6b"}
THEME_BRAND = {"--bg": "#232a2f", "--panel": "#2b3439", "--field": "#1c2327", "--line": "#3c4a52", "--fg": "#e8ecee",
               "--dim": "#9fb0b9", "--accent": ORANGE, "--sel": "#ffab91", "--ok": "#8fd18f", "--warn": "#f0c060",
               "--bad": "#ff6b6b"}


def icon_svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">\n{body}\n</svg>\n'


def palette_mock(theme, title):
    variables = ";".join(f"{name}:{value}" for name, value in theme.items())
    swatches = "".join(f'<span class="swatch" style="background:{value}" title="{name} {value}"><i>{name[2:]}</i></span>'
                       for name, value in theme.items())
    return f'''<div class="mock" style="{variables}"><div class="mock-title">{title}</div>
<div class="mock-body"><div class="mock-row"><label>Machine</label><span class="field">RoverC_1965</span><button class="primary">Import</button><button>Cancel</button></div>
<table><tr><th>Holder</th><th>Tool</th><th>State</th></tr><tr><td>T1</td><td>Mill 12 mm</td><td class="ok">mounted</td></tr>
<tr class="selected"><td>T2</td><td>Drill 8 mm</td><td class="warn">worn</td></tr><tr><td>T3</td><td>Saw 180</td><td class="bad">missing</td></tr></table>
<div class="swatches">{swatches}</div></div></div>'''


def toolbar(theme_class, size):
    tools = "".join(f'<div class="tool"><img src="{name}.svg" width="{size}"><span>{label}</span></div>'
                    for name, (label, _) in VIEW_ICONS.items())
    return f'<div class="toolbar {theme_class}">{tools}</div>'


def comparison(today_icons):
    return "".join(f'''<tr><td>{label}</td><td class="light-cell"><img src="{today_icons}/{name}/32x32.png" width="32"></td>
<td class="light-cell"><img src="{name}.svg" width="32"></td><td class="dark-cell"><img src="{today_icons}/{name}/32x32.png" width="32"></td>
<td class="dark-cell"><img src="{name}.svg" width="32"></td><td class="light-cell"><img src="{name}.svg" width="16"> <img src="{name}.svg" width="64"></td></tr>'''
                   for name, (label, _) in VIEW_ICONS.items())


STYLE = """
body { font-family: Segoe UI, Arial, sans-serif; margin: 24px; background: #f3f4f6; color: #222; }
section { background: #fff; border-radius: 10px; padding: 16px; margin-bottom: 16px; }
h2 { margin: 0 0 4px; font-size: 18px; } p { margin: 0 0 12px; color: #555; }
.toolbar { display: flex; gap: 18px; padding: 12px 16px; border-radius: 6px; margin-bottom: 10px; }
.toolbar.light { background: #f5f5f5; border: 1px solid #ddd; color: #333; } .toolbar.dark { background: #3a3f46; color: #ddd; }
.tool { display: flex; flex-direction: column; align-items: center; gap: 4px; font-size: 11px; width: 92px; text-align: center; }
table.compare td, table.compare th { padding: 8px 14px; text-align: center; } .light-cell { background: #f5f5f5; } .dark-cell { background: #3a3f46; }
.row { display: flex; gap: 16px; flex-wrap: wrap; }
.mock { width: 460px; background: var(--bg); color: var(--fg); border-radius: 8px; overflow: hidden; font-size: 13px; }
.mock-title { background: var(--panel); padding: 8px 12px; border-bottom: 1px solid var(--line); font-weight: 600; }
.mock-body { padding: 12px 12px 26px; } .mock-row { display: flex; gap: 8px; align-items: center; margin-bottom: 10px; }
.mock label { color: var(--dim); } .field { background: var(--field); border: 1px solid var(--line); padding: 4px 8px; border-radius: 4px; flex: 1; }
.mock button { background: var(--panel); color: var(--fg); border: 1px solid var(--line); border-radius: 4px; padding: 5px 12px; }
.mock button.primary { background: var(--accent); border-color: var(--accent); color: #fff; }
.mock table { width: 100%; border-collapse: collapse; } .mock th { text-align: left; color: var(--dim); font-weight: 600; border-bottom: 1px solid var(--line); padding: 4px; }
.mock td { padding: 4px; border-bottom: 1px solid var(--line); } .mock tr.selected td { background: color-mix(in srgb, var(--sel) 25%, transparent); }
.ok { color: var(--ok); } .warn { color: var(--warn); } .bad { color: var(--bad); }
.swatches { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 12px; } .swatch { width: 38px; height: 30px; border-radius: 4px; border: 1px solid #0003; position: relative; }
.swatch i { position: absolute; bottom: -15px; left: 0; font-size: 9px; font-style: normal; color: var(--dim); }
"""


def preview(today_icons):
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>bsFusion add-in icons and theme - samples</title>
<style>{STYLE}</style></head><body><h1>bsFusion add-in - icons and theme (samples)</h1>
<p>The six view icons redrawn in the bsFusion brand (slate, steel, wood, orange), and the palettes' color theme with the brand's orange accent.</p>
<section><h2>Toolbar - Fusion light and dark</h2><p>32 px, as in Fusion's toolbar.</p>{toolbar("light", 32)}{toolbar("dark", 32)}</section>
<section><h2>Today vs new</h2><p>32 px on light and dark, and the new icon at 16 and 64 px.</p>
<table class="compare"><tr><th>View</th><th>Today (light)</th><th>New (light)</th><th>Today (dark)</th><th>New (dark)</th><th>New 16 / 64</th></tr>{comparison(today_icons)}</table></section>
<section><h2>Palette theme</h2><p>Today's palettes (blue accent) and the brand theme (orange accent, slate background). Status colors stay.</p>
<div class="row">{palette_mock(THEME_TODAY, "Machine tooling - today")}{palette_mock(THEME_BRAND, "Machine tooling - bsFusion theme")}</div></section>
</body></html>
'''


def main(out_dir, today_icons=""):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, (_, body) in VIEW_ICONS.items():
        (out / f"{name}.svg").write_text(icon_svg(body), encoding="utf-8")
    (out / "preview.html").write_text(preview(today_icons), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:3])
