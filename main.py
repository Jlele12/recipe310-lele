#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive (u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "3-ingredient flex: butter, garlic, instant noodles, 4 minutes, tastes like a 40 dollar trattoria, costs 90 cents and one bad decision."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
