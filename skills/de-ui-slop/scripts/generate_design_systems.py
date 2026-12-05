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

RADIUS_NAMES = ("xs", "sm", "md", "lg", "xl", "2xl", "3xl")
RADIUS_PROFILES = (
    (0, 0, 0, 0, 0, 0, 0),
    (0, 0, 2, 3, 4, 6, 8),
    (0, 2, 4, 6, 8, 12, 16),
    (0, 2, 5, 9, 14, 22, 32),
    (1, 2, 3, 4, 6, 9, 14),
    (2, 3, 5, 8, 12, 16, 24),
    (3, 5, 8, 12, 16, 24, 32),
    (4, 6, 10, 16, 24, 36, 48),
)

BLACK = (0, 0, 0)
WHITE = (1, 0, 0)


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


def oklch(color):
    lightness, chroma, hue = color
    return f"oklch({lightness:.5f} {chroma:.5f} {hue:.3f})"


def luminance(color):
    red, green, blue = linear_srgb(*color)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(first, second):
    darker, lighter = sorted((first, second))
    return (lighter + 0.05) / (darker + 0.05)


def contrasting_variant(color, adjacent, *, toward):
    # Leave room for rounding when the color is serialized.
    minimum = 3.01
    if all(contrast(luminance(color), neighbor) >= minimum for neighbor in adjacent):
        return color

    lightness, chroma, hue = color
    passing = (toward, 0, hue)
    failing_lightness = lightness
    for _ in range(18):
        middle = (failing_lightness + passing[0]) / 2
        candidate = (middle, chroma, hue)
        if not all(0 <= channel <= 1 for channel in linear_srgb(middle, chroma / 0.98, hue)):
            candidate = (middle, min(chroma, 0.98 * gamut_chroma(middle, hue)), hue)
        if all(contrast(luminance(candidate), neighbor) >= minimum for neighbor in adjacent):
            passing = candidate
        else:
            failing_lightness = middle
    return passing


def brand_colors(rng):
    while True:
        lightness = rng.uniform(0.47, 0.76)
        hue = rng.uniform(0, 360)
        chroma = gamut_chroma(lightness, hue) * rng.uniform(0.35, 0.65)

        accent_hue = (hue + rng.uniform(118, 142)) % 360
        accent_lightness = lightness + rng.uniform(-0.04, 0.04)
        accent_chroma = gamut_chroma(accent_lightness, accent_hue) * rng.uniform(0.90, 0.98)
        if accent_chroma > chroma + 0.0001:
            return (lightness, chroma, hue), (accent_lightness, accent_chroma, accent_hue)


def theme_colors(rng, lightness, hue, lift, accent, *, toward, max_chroma):
    chroma = min(rng.uniform(0.003, max_chroma), 0.75 * gamut_chroma(lightness, hue))
    surface_lightness = lightness + lift
    surface_chroma = min(
        chroma * rng.uniform(0.75, 1.15),
        0.75 * gamut_chroma(surface_lightness, hue),
    )
    background = (lightness, chroma, hue)
    surface = (surface_lightness, surface_chroma, hue)
    adjacent = (luminance(background), luminance(surface))
    return {
        "background": oklch(background),
        "surface": oklch(surface),
        "accent-strong": oklch(contrasting_variant(accent, adjacent, toward=toward)),
        "border": oklch(contrasting_variant(background, adjacent, toward=toward)),
    }


def design_system(rng, radii):
    if rng.random() < 0.05:
        heading = body = rng.choice(SHARED_FONTS)
    else:
        body = rng.choice(BODY_FONTS)
        heading = rng.choice([family for family in HEADING_FONTS if family != body])
    primary, accent = brand_colors(rng)
    lightness, chroma, hue = primary
    primary_luminance = luminance((round(lightness, 5), round(chroma, 5), round(hue, 3)))
    on_primary = max(
        (BLACK, WHITE), key=lambda color: contrast(luminance(color), primary_luminance)
    )
    neutral_hue = rng.uniform(0, 360)
    return {
        "fonts": {"heading": heading, "body": body, "mono": rng.choice(MONO_FONTS)},
        "colors": {
            "primary": oklch(primary),
            "on-primary": oklch(on_primary),
            "accent": oklch(accent),
            "light": theme_colors(
                rng, rng.uniform(0.93, 0.965), neutral_hue, rng.uniform(0.018, 0.03), accent,
                toward=0, max_chroma=0.018,
            ),
            "dark": theme_colors(
                rng, rng.uniform(0.15, 0.23), neutral_hue, rng.uniform(0.03, 0.06), accent,
                toward=1, max_chroma=0.025,
            ),
        },
        "radii": {name: f"{radius}px" for name, radius in zip(RADIUS_NAMES, radii)},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, help="reproduce a set of three starters")
    rng = random.Random(parser.parse_args().seed)
    profiles = rng.sample(RADIUS_PROFILES, 3)
    print(json.dumps([design_system(rng, radii) for radii in profiles], indent=2))


if __name__ == "__main__":
    main()
