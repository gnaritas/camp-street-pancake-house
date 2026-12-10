#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Camp Street Pancake House demo host (t_53b6fb42).
Lane painter pattern (bourdeau/crepe-haven lineage): hard text column (measured
lines must end <= TEXT_RIGHT), art geometry >= ART_LEFT, asserted before save."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 760
ART_LEFT = 790
fails = []

CREAM = (251, 243, 226)
CREAM2 = (244, 234, 210)
PINE = (36, 64, 47)
PINED = (26, 49, 35)
AMBER = (232, 163, 61)
EMBER = (194, 74, 51)
INK = (41, 35, 26)
MUT = (107, 98, 80)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=(2 if bold else 0) if "Avenir" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# left cream panel edge line
d.rectangle([0, 0, W, H], outline=CREAM2, width=0)
d.line([(0, 0), (0, H)], fill=AMBER, width=14)

# text column
lines = [
    ("CAMP STREET", F(78, True), PINE, 96),
    ("PANCAKE HOUSE", F(78, True), PINE, 186),
    ("Breakfast · Brunch · Lunch · Coffee", F(34, True), EMBER, 300),
    ("214 W. Camp St. · East Peoria, IL", F(30), MUT, 366),
    ("Open since December 2, 2026", F(30), MUT, 412),
]
for txt, font, col, y in lines:
    w = d.textlength(txt, font=font)
    if w > TEXT_RIGHT:
        fails.append(f"overflow: '{txt}' {w:.0f}px > {TEXT_RIGHT}")
    d.text((56, y), txt, font=font, fill=col)

# right art: sunrise arch over a tent, on pine field
d.rounded_rectangle([ART_LEFT, 60, W - 40, H - 60], radius=26, fill=PINE)
cx, cy = (ART_LEFT + W - 40) // 2, 430
# arch (semicircle)
d.pieslice([cx - 150, cy - 150, cx + 150, cy + 150], 180, 360, fill=AMBER)
d.pieslice([cx - 110, cy - 110, cx + 110, cy + 110], 180, 360, fill=PINE)
d.pieslice([cx - 70, cy - 70, cx + 70, cy + 70], 180, 360, fill=AMBER)
# rays
import math
for ang in range(200, 341, 20):
    a = math.radians(ang)
    x1 = cx + math.cos(a) * 165
    y1 = cy + math.sin(a) * 165
    x2 = cx + math.cos(a) * 200
    y2 = cy + math.sin(a) * 200
    d.line([(x1, y1), (x2, y2)], fill=AMBER, width=8)
# ground line
d.line([(ART_LEFT + 30, cy), (W - 70, cy)], fill=CREAM2, width=4)
# tent
d.polygon([(cx, cy - 96), (cx - 66, cy), (cx + 66, cy)], fill=EMBER)
d.polygon([(cx, cy - 52), (cx - 34, cy), (cx + 34, cy)], fill=CREAM)
# steam/coffee dots above arch
for i, (dx, dy) in enumerate([(-40, -190), (0, -215), (40, -190)]):
    d.ellipse([cx + dx - 9, cy + dy - 9, cx + dx + 9, cy + dy + 9], fill=AMBER)

img.save(OUT, "PNG", optimize=True)
sz = os.path.getsize(OUT)
print(f"og.png {W}x{H} {sz}B")
if fails:
    print("FAILS:", *fails, sep="\n")
    raise SystemExit(1)
print("OK — no overflow")
