"""Copies the site's own images from build/brand into assets/images/brand (committed), compacted.

    python publish_web_images.py

Run export_logos.py first; only the images the site shows are copied, each compacted on the way.
"""
import sys

from brand_output import BUILD, WEB_IMAGES, write_compacted_copy

SITE_IMAGES = (
    "icon/icon-64.svg",  # the site header (_config.yml logo)
    "favicon/favicon-16.svg",  # the browser tab
    "favicon/apple-touch-icon-180.png",  # the iOS home-screen icon (iOS takes no SVG)
)


def main():
    missing = [image for image in SITE_IMAGES if not (BUILD / image).is_file()]
    if missing:
        sys.exit(f"not built yet: {', '.join(missing)} (run export_logos.py first)")
    for image in SITE_IMAGES:
        write_compacted_copy(BUILD / image, WEB_IMAGES / image)
        print(WEB_IMAGES / image)


if __name__ == "__main__":
    main()
