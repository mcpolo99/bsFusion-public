"""Copies the site's own images from build/brand into assets/images/brand (committed), compacted.

    python publish_web_images.py

Run export_logos.py and addin_icons.py first; only the images the site shows are copied, each always compressed on the way
(brand_output.write_compacted_copy); the size before and after is printed.
"""
import sys

from addin_icons import VIEW_ICONS
from brand_output import BUILD, WEB_IMAGES, write_compacted_copy

SITE_IMAGES = (
    "icon/icon-64.svg",  # the site header (_config.yml logo)
    "favicon/favicon-16.svg",  # the browser tab
    "favicon/apple-touch-icon-180.png",  # the iOS home-screen icon (iOS takes no SVG)
    *(f"addin-icons/{view}.svg" for view in VIEW_ICONS),  # each add-in view on the Features page
)


def main():
    missing = [image for image in SITE_IMAGES if not (BUILD / image).is_file()]
    if missing:
        sys.exit(f"not built yet: {', '.join(missing)} (run export_logos.py and addin_icons.py first)")
    for image in SITE_IMAGES:
        source = BUILD / image
        target = write_compacted_copy(source, WEB_IMAGES / image)
        print(f"{source.stat().st_size:>7} -> {target.stat().st_size:>7} bytes  {target}")


if __name__ == "__main__":
    main()
