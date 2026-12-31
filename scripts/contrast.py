#!/usr/bin/env python3
"""Recomputes every WCAG contrast ratio in tokens.json. Run after any color change.

    python3 scripts/contrast.py

Prints each pair in tokens.json's "contrast-pairs" with its ratio and which
WCAG AA levels it clears: text (4.5), large text (3.0).
"""
import json
from pathlib import Path


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    channels = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def ratio(a: str, b: str) -> float:
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main() -> None:
    tokens = json.loads((Path(__file__).resolve().parent.parent / "tokens.json").read_text())
    colors = {name: entry["value"] for group in tokens["color"].values() for name, entry in group.items()}
    print(f"{'foreground':<16}{'background':<12}{'ratio':>6}  {'AA':<11}rule")
    for pair in tokens["contrast-pairs"]:
        r = ratio(colors[pair["fg"]], colors[pair["bg"]])
        level = "text" if r >= 4.5 else "large only" if r >= 3 else "fails"
        print(f"{pair['fg']:<16}{pair['bg']:<12}{r:>6.2f}  {level:<11}{pair['rule']}")


if __name__ == "__main__":
    main()
