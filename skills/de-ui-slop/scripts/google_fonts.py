"""Build font pools from the public feeds used by Google Fonts."""

import json
from urllib.request import urlopen

METADATA_URL = "https://fonts.google.com/metadata/"
MIN_WEEKLY_SERVINGS = 10_000_000
MAX_WEEKLY_SERVINGS = 30_000_000_000
EXCLUDED_FAMILIES = {
    "jetbrains mono", "inter", "instrument serif", "fraunces",
    "geist", "geist mono", "figtree", "space grotesk",
}


def fetch_metadata(endpoint):
    with urlopen(METADATA_URL + endpoint, timeout=20) as response:
        body = response.read().decode("utf-8")
    # Google's public feeds prefix JSON with an XSSI guard.
    prefix = ")]}'"
    return json.loads(body.removeprefix(prefix).lstrip())


def font_pools(catalog, stats):
    weekly_servings = {
        row["family"].casefold(): row.get("viewsByDateRange", {}).get("7day", {}).get("views")
        for row in stats
    }
    pools = {"heading": [], "body": [], "mono": []}
    for row in sorted(catalog, key=lambda font: font["family"].casefold()):
        family = row["family"]
        key = family.casefold()
        servings = weekly_servings.get(key)
        if (
            key in EXCLUDED_FAMILIES
            or "latin" not in row["subsets"]
            or type(servings) is not int
            or not MIN_WEEKLY_SERVINGS <= servings <= MAX_WEEKLY_SERVINGS
            or row.get("colorCapabilities")
        ):
            continue

        styles = row["fonts"]
        category = row["category"]
        classifications = set(row.get("classifications", []))
        if (
            category == "Handwriting"
            or classifications & {"Symbols", "Handwriting"}
            or "400" not in styles
        ):
            continue
        if category == "Monospace" or "Monospace" in classifications:
            pools["mono"].append(family)
            continue

        if not {"600", "700"}.intersection(styles):
            continue
        if category in {"Sans Serif", "Serif"} and "Display" not in classifications:
            pools["heading"].append(family)
            if "400i" in styles:
                pools["body"].append(family)
        elif (
            row.get("stroke") in {"Sans Serif", "Serif", "Slab Serif"}
            and (category == "Display" or "Display" in classifications)
            and ("400i" in styles or any(axis["tag"] == "opsz" for axis in row.get("axes", [])))
        ):
            pools["heading"].append(family)

    if len(pools["body"]) < 6 or len(pools["mono"]) < 3:
        raise ValueError("Google Fonts returned too few eligible families to build three distinct starters.")
    return pools


def load_font_pools():
    return font_pools(fetch_metadata("fonts")["familyMetadataList"], fetch_metadata("stats"))


def select_fonts(rng, pools):
    used = set()
    options = []
    for _ in range(3):
        body = rng.choice([family for family in pools["body"] if family not in used])
        heading = body if rng.random() < 0.05 else rng.choice(
            [family for family in pools["heading"] if family != body and family not in used]
        )
        mono = rng.choice([family for family in pools["mono"] if family not in used])
        options.append({"heading": heading, "body": body, "mono": mono})
        used.update((heading, body, mono))
    return options
