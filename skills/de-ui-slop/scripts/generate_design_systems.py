#!/usr/bin/env python3
"""Print three design-system starters as JSON."""

import argparse
import json
import math
import random

HEADING_FONTS = (
    "Archivo", "Asul", "Barlow Condensed", "Bricolage Grotesque",
    "Chivo", "Cormorant Garamond", "DM Sans", "DM Serif Text", "Fahkwang",
    "Gloock", "Manrope", "Montagu Slab", "News Cycle", "Playfair Display",
    "Space Grotesk", "Unbounded",
)

BODY_FONTS = (
    "Archivo", "Atkinson Hyperlegible", "Chivo", "DM Sans",
    "Hedvig Letters Sans", "IBM Plex Sans", "Manrope", "Mulish", "Overpass",
    "Public Sans", "Rethink Sans", "Source Sans 3", "Work Sans",
)

MONO_FONTS = (
    "Azeret Mono", "DM Mono", "IBM Plex Mono", "Inconsolata", "Martian Mono",
    "Red Hat Mono", "Roboto Mono", "Source Code Pro", "Space Mono",
)
SHARED_FONTS = tuple(family for family in HEADING_FONTS if family in BODY_FONTS)


def linear_srgb(lightness, chroma, hue):
    """Convert OKLCH to linear sRGB for gamut testing."""
    angle = math.radians(hue)
    a = chroma * math.cos(angle)
    b = chroma * math.sin(angle)
    l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


def gamut_chroma(lightness, hue):
    low, high = 0.0, 0.5
    for _ in range(24):
        middle = (low + high) / 2
        if all(0 <= channel <= 1 for channel in linear_srgb(lightness, middle, hue)):
            low = middle
        else:
            high = middle
    return low


def oklch(lightness, chroma, hue):
    return f"oklch({lightness:.5f} {chroma:.5f} {hue:.3f})"


def brand_colors(rng):
    while True:
        lightness = rng.uniform(0.47, 0.76)
        hue = rng.uniform(0, 360)
        chroma = gamut_chroma(lightness, hue) * rng.uniform(0.35, 0.65)

        accent_hue = (hue + rng.uniform(118, 142)) % 360
        accent_lightness = lightness + rng.uniform(-0.04, 0.04)
        accent_chroma = gamut_chroma(accent_lightness, accent_hue) * rng.uniform(0.90, 0.98)
        if accent_chroma > chroma + 0.0001:
            return oklch(lightness, chroma, hue), oklch(
                accent_lightness, accent_chroma, accent_hue
            )


def background_and_surface(rng, lightness, hue, lift):
    chroma = min(rng.uniform(0.003, 0.025), 0.75 * gamut_chroma(lightness, hue))
    surface_lightness = lightness + lift
    surface_chroma = min(
        chroma * rng.uniform(0.75, 1.15),
        0.75 * gamut_chroma(surface_lightness, hue),
    )
    return {
        "background": oklch(lightness, chroma, hue),
        "surface": oklch(surface_lightness, surface_chroma, hue),
    }


def design_system(rng):
    if rng.random() < 0.05:
        heading = body = rng.choice(SHARED_FONTS)
    else:
        body = rng.choice(BODY_FONTS)
        heading = rng.choice([family for family in HEADING_FONTS if family != body])
    primary, accent = brand_colors(rng)
    neutral_hue = rng.uniform(0, 360)
    radius_unit = rng.choice((1, 1.5, 2, 2.5, 3))
    radius_steps = {"xs": 1, "sm": 2, "md": 3, "lg": 4, "xl": 6, "2xl": 8, "3xl": 12}
    return {
        "fonts": {"heading": heading, "body": body, "mono": rng.choice(MONO_FONTS)},
        "colors": {
            "primary": primary,
            "accent": accent,
            "light": background_and_surface(
                rng, rng.uniform(0.93, 0.965), neutral_hue, rng.uniform(0.018, 0.03)
            ),
            "dark": background_and_surface(
                rng, rng.uniform(0.15, 0.23), neutral_hue, rng.uniform(0.03, 0.06)
            ),
        },
        "radii": {name: f"{radius_unit * step:g}px" for name, step in radius_steps.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, help="reproduce a set of three starters")
    rng = random.Random(parser.parse_args().seed)
    print(json.dumps([design_system(rng) for _ in range(3)], indent=2))


if __name__ == "__main__":
    main()
