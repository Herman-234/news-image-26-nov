#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page, 1024x1024.

Six real stories from Thursday 26 November 2026, each verified against
public reporting that day (BBC, Al Jazeera, The Guardian, OneTurn):
Kuwait drone attack, ECB chief, US tariffs, Bangkok refinery blast,
DR Congo Ebola, Ibiza tanker. Pillow draws it; every number below is
fixed, so the same command always writes the same bytes.

Usage:  python3 build_image.py   # writes entry.png beside this file
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "/usr/share/fonts/truetype/dejavu"
W, H = 1024, 1024

NAVY = (13, 27, 62)
GOLD = (201, 162, 39)
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
SKY = (214, 232, 240)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_LEAD = font("DejaVuSans-Bold.ttf", 44)
F_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_BODY = font("DejaVuSans.ttf", 24)
F_SMALL = font("DejaVuSans.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 20)
F_FOOT = font("DejaVuSans-Bold.ttf", 22)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width, word by word."""
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, gap=6):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def tag(draw, xy, label, fill):
    x, y = xy
    w = draw.textlength(label, font=F_TAG) + 20
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=6, fill=fill)
    draw.text((x + 10, y + 4), label, font=F_TAG, fill=WHITE)
    return w


def drone(draw, cx, cy, s):
    """Quad-rotor drone pictogram."""
    body = (cx - 26 * s, cy - 10 * s, cx + 26 * s, cy + 10 * s)
    draw.rounded_rectangle(body, radius=8 * s, fill=INK)
    for dx, dy in ((-38, -22), (38, -22), (-38, 22), (38, 22)):
        draw.ellipse([cx + dx * s - 14 * s, cy + dy * s - 5 * s,
                      cx + dx * s + 14 * s, cy + dy * s + 5 * s], fill=GREY)
        draw.line([cx + dx * s * 0.7, cy + dy * s * 0.7,
                   cx + dx * s, cy + dy * s], fill=GREY, width=4)
    draw.ellipse([cx - 8 * s, cy - 8 * s, cx + 8 * s, cy + 8 * s], fill=RED)


def bank(draw, cx, cy, s):
    """Bank / ECB columns pictogram."""
    draw.rectangle([cx - 55 * s, cy - 28 * s, cx + 55 * s, cy - 18 * s], fill=TEAL)
    for i in (-36, -12, 12, 36):
        draw.rectangle([cx + i * s - 6 * s, cy - 18 * s,
                        cx + i * s + 6 * s, cy + 22 * s], fill=TEAL)
    draw.rectangle([cx - 55 * s, cy + 22 * s, cx + 55 * s, cy + 30 * s], fill=TEAL)
    draw.polygon([(cx - 62 * s, cy - 28 * s), (cx, cy - 52 * s),
                  (cx + 62 * s, cy - 28 * s)], fill=GOLD)


def flame(draw, cx, cy, s):
    """Refinery flame pictogram."""
    draw.polygon([(cx - 30 * s, cy + 30 * s), (cx - 34 * s, cy - 6 * s),
                  (cx - 12 * s, cy - 14 * s), (cx - 6 * s, cy - 44 * s),
                  (cx + 10 * s, cy - 12 * s), (cx + 30 * s, cy - 18 * s),
                  (cx + 30 * s, cy + 30 * s)], fill=(230, 90, 20))
    draw.polygon([(cx - 14 * s, cy + 30 * s), (cx - 12 * s, cy + 4 * s),
                  (cx + 2 * s, cy - 16 * s), (cx + 14 * s, cy + 30 * s)],
                 fill=GOLD)
    draw.rectangle([cx - 44 * s, cy + 30 * s, cx + 44 * s, cy + 38 * s], fill=INK)


def virus(draw, cx, cy, s):
    """Ebola virus pictogram: spiked circle."""
    import math
    for k in range(10):
        a = k * math.pi / 5
        x2, y2 = cx + 30 * s * math.cos(a), cy + 30 * s * math.sin(a)
        draw.line([cx, cy, x2, y2], fill=RED, width=5)
        draw.ellipse([x2 - 6 * s, y2 - 6 * s, x2 + 6 * s, y2 + 6 * s], fill=RED)
    draw.ellipse([cx - 24 * s, cy - 24 * s, cx + 24 * s, cy + 24 * s], fill=RED)
    draw.ellipse([cx - 10 * s, cy - 12 * s, cx + 4 * s, cy + 2 * s], fill=(255, 150, 150))


def tanker(draw, cx, cy, s):
    """Capsized tanker pictogram."""
    draw.polygon([(cx - 58 * s, cy + 6 * s), (cx + 58 * s, cy + 6 * s),
                  (cx + 40 * s, cy + 34 * s), (cx - 40 * s, cy + 34 * s)],
                 fill=NAVY)
    draw.rectangle([cx - 20 * s, cy - 22 * s, cx + 8 * s, cy + 6 * s], fill=RED)
    draw.rectangle([cx - 58 * s, cy + 34 * s, cx + 58 * s, cy + 40 * s], fill=TEAL)
    for wx in (-44, -14, 16, 46):
        draw.arc([cx + wx * s - 14 * s, cy + 44 * s, cx + wx * s + 14 * s,
                  cy + 58 * s], 200, 340, fill=TEAL, width=4)


def percent(draw, cx, cy, s):
    """Tariff tag pictogram."""
    draw.rounded_rectangle([cx - 52 * s, cy - 34 * s, cx + 52 * s, cy + 34 * s],
                           radius=12 * s, fill=WHITE, outline=RED, width=5)
    draw.text((cx - 34 * s, cy - 26 * s), "%", font=font("DejaVuSans-Bold.ttf", 52),
              fill=RED)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead.
d.rectangle([0, 0, W, 132], fill=NAVY)
d.text((32, 16), "THE WORLD IN ONE IMAGE", font=F_TITLE, fill=WHITE)
d.text((32, 88), "THURSDAY 26 NOVEMBER 2026", font=F_DATE, fill=GOLD)
d.rectangle([0, 132, W, 140], fill=GOLD)

# Lead story: Kuwait drone attack.
d.rectangle([28, 160, 996, 470], outline=INK, width=3)
tag(d, (48, 176), "LEAD  •  KUWAIT", RED)
y = para(d, (48, 216), "Drone attack kills 2 Italians in Kuwait",
         F_LEAD, 640)
para(d, (48, y + 8),
     "Italy and Kuwait blame Iran for the strike on two technicians. "
     "Tehran denies any role as Gulf tensions spike.",
     F_BODY, 640)
d.rectangle([716, 176, 976, 452], fill=SKY)
drone(d, 846, 290, 1.6)
d.text((736, 400), "2 DEAD  •  IRAN DENIES ROLE", font=F_TAG, fill=RED)

# Middle row: ECB + tariffs.
d.rectangle([28, 490, 502, 742], outline=INK, width=2)
tag(d, (48, 506), "ECONOMY  •  FRANKFURT", TEAL)
bank(d, 400, 600, 1.0)
para(d, (48, 650), "Spain's Hernández de Cos picked to lead the ECB",
     F_HEAD, 434)
para(d, (48, 716), "Succeeds Christine Lagarde.", F_SMALL, 434, fill=GREY)

d.rectangle([522, 490, 996, 742], outline=INK, width=2)
tag(d, (542, 506), "TRADE  •  WASHINGTON", RED)
percent(d, 880, 600, 1.0)
para(d, (542, 650), "US proposes new tariffs on 14 trading partners",
     F_HEAD, 434)
para(d, (542, 716), "Trump cites industrial overcapacity.", F_SMALL, 434, fill=GREY)

# Bottom row: three stories.
boxes = [
    (28, "DISASTER  •  BANGKOK", "Refinery blast injures 9",
     "Three critically hurt after an oil refinery explosion.", flame),
    (352, "HEALTH  •  DR CONGO", "Ebola cases pass 12,000",
     "Second-largest outbreak on record, officials say.", virus),
    (676, "DISASTER  •  IBIZA", "Diesel tanker capsizes",
     "7,000 tonnes aboard; one crew member dies.", tanker),
]
for x0, label, head, body, icon in boxes:
    d.rectangle([x0, 762, x0 + 304, 962], outline=INK, width=2)
    tag(d, (x0 + 14, 776), label, NAVY)
    icon(d, x0 + 152, 852, 1.0)
    para(d, (x0 + 14, 886), head, font("DejaVuSans-Bold.ttf", 25), 276)
    para(d, (x0 + 14, 922), body, F_SMALL, 276, fill=GREY)

# Footer ticker.
d.rectangle([0, 980, W, 1024], fill=NAVY)
d.text((28, 992), "ALSO: Russia–Ukraine strikes widen to the Baltic & Mediterranean  •  UK net migration lowest since 1997  •  HIV jab reaches Africa",
       font=font("DejaVuSans.ttf", 18), fill=WHITE)

img.save(os.path.join(HERE, "entry.png"), optimize=True)
print("wrote entry.png", os.path.getsize(os.path.join(HERE, "entry.png")), "bytes")
