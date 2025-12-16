#!/usr/bin/env python3
"""Generate Station Blackout theme variants."""
import json
import re
from pathlib import Path

BASE_THEME = Path(__file__).parent / "themes" / "station-blackout.json"

# Color mappings for variants
VARIANTS = {
    "yellow": {
        "name": "Station Blackout - Caution",
        "replace": {
            "#ff8800": "#ffcc00",  # primary orange -> yellow
            "#ffaa44": "#ffdd44",  # light orange -> light yellow
            "#cc6600": "#cc9900",  # dark orange -> dark yellow
            "#ff6600": "#ffbb00",  # bright orange -> bright yellow
            "#ffcc88": "#ffee88",  # pale orange -> pale yellow
            "#663300": "#665500",  # bg tint
            "#332200": "#333300",  # darker bg tint
            "#331100": "#332200",  # diff removed bg
        }
    },
    "green": {
        "name": "Station Blackout - Nominal",
        "replace": {
            "#ff8800": "#00ff66",  # primary orange -> green
            "#ffaa44": "#66ff99",  # light orange -> light green
            "#cc6600": "#00cc44",  # dark orange -> dark green
            "#ff6600": "#00ee55",  # bright orange -> bright green
            "#ffcc88": "#99ffbb",  # pale orange -> pale green
            "#ff4400": "#ff4400",  # keep error red
            "#663300": "#003322",  # bg tint
            "#332200": "#002211",  # darker bg tint
            "#331100": "#220011",  # diff removed bg
        }
    },
    "code-red": {
        "name": "Station Blackout - Code Red",
        "replace": {
            "#ff8800": "#ff3333",  # primary orange -> red
            "#ffaa44": "#ff6666",  # light orange -> light red
            "#cc6600": "#cc2222",  # dark orange -> dark red
            "#ff6600": "#ff4444",  # bright orange -> bright red
            "#ffcc88": "#ffaaaa",  # pale orange -> pale red
            "#ff4400": "#ff0000",  # error -> bright red
            "#663300": "#330000",  # bg tint
            "#332200": "#220000",  # darker bg tint
            "#331100": "#110000",  # diff removed bg
        }
    }
}

# Backgrounds to make transparent for Glass variants
GLASS_REPLACEMENTS = {
    "#0c0c0c": "#0c0c0cdd",  # editor background
    "#080808": "#080808dd",  # panel/sidebar background
    "#000000": "#000000dd",  # pure black backgrounds
}

def load_base_theme():
    with open(BASE_THEME) as f:
        return json.load(f)

def replace_colors(theme_str: str, replacements: dict) -> str:
    for old, new in replacements.items():
        theme_str = re.sub(re.escape(old), new, theme_str, flags=re.IGNORECASE)
    return theme_str

def generate_variant(base: dict, variant_name: str, config: dict, glass: bool = False) -> dict:
    # Convert to string for replacement
    theme_str = json.dumps(base, indent="\t")

    # Apply color replacements
    theme_str = replace_colors(theme_str, config["replace"])

    # Apply glass effect if needed
    if glass:
        theme_str = replace_colors(theme_str, GLASS_REPLACEMENTS)

    # Parse back
    theme = json.loads(theme_str)

    # Update name
    name = config["name"]
    if glass:
        name += " Glass"
    theme["name"] = name

    return theme

def main():
    base = load_base_theme()
    themes_dir = Path(__file__).parent / "themes"

    # Generate base glass variant
    glass_base = json.loads(json.dumps(base))
    glass_str = json.dumps(glass_base, indent="\t")
    glass_str = replace_colors(glass_str, GLASS_REPLACEMENTS)
    glass_theme = json.loads(glass_str)
    glass_theme["name"] = "Station Blackout Glass"

    with open(themes_dir / "station-blackout-glass.json", "w") as f:
        json.dump(glass_theme, f, indent="\t")
    print("Generated: station-blackout-glass.json")

    # Generate each variant
    for variant_key, config in VARIANTS.items():
        # Solid variant
        theme = generate_variant(base, variant_key, config, glass=False)
        filename = f"station-blackout-{variant_key}.json"
        with open(themes_dir / filename, "w") as f:
            json.dump(theme, f, indent="\t")
        print(f"Generated: {filename}")

        # Glass variant
        theme_glass = generate_variant(base, variant_key, config, glass=True)
        filename_glass = f"station-blackout-{variant_key}-glass.json"
        with open(themes_dir / filename_glass, "w") as f:
            json.dump(theme_glass, f, indent="\t")
        print(f"Generated: {filename_glass}")

if __name__ == "__main__":
    main()
