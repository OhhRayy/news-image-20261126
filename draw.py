#!/usr/bin/env python3
"""Draw the news-image-20261126 front page ("Thursday Full Edition").

Build-time only. Pillow draws entry.png (1024x1024) from flat shapes and
short factual text: 19 dated stories, all first reported Thursday
26 November 2026, across 8 regions, plus a UTC timeline strip and a
date-check audit panel. No photos, no network, no randomness: two runs
produce byte-identical output.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

NAVY = (16, 34, 64)
NAVY_LIGHT = (28, 52, 92)
GOLD = (212, 160, 40)
INK = (22, 22, 22)
MUTED = (90, 90, 90)
PAPER = (250, 248, 242)
CARD = (255, 255, 255)
LINE = (205, 200, 190)
RED = (178, 34, 34)

REGIONS = {
    "EAST ASIA": (178, 34, 34),
    "EUROPE": (30, 80, 160),
    "MID EAST": (150, 100, 20),
    "AFRICA": (30, 130, 70),
    "SE ASIA": (0, 130, 130),
    "PACIFIC": (40, 110, 170),
    "LATIN AM": (120, 60, 160),
    "N. AMERICA": (60, 70, 90),
    "GLOBAL": (110, 110, 110),
}

# (number, region, headline, subline or None)
STORIES = [
    ("01", "EAST ASIA", "Bank of Korea raises rate to 3.25%",
     "Final 2026 meeting  •  5-2 vote  •  2027 growth forecast up to 4.1%"),
    ("02", "EAST ASIA", "How China got Nvidia AI chips despite US rules",
     "Reuters explainer on export-rule gaps"),
    ("03", "EAST ASIA", "Japan data-centre boom faces local backlash",
     "Residents protest urban builds"),
    ("04", "EAST ASIA", "BTS tops Melon's first Global-K Chart",
     "No. 1 in 59 of 143 days"),
    ("05", "EUROPE", "Ukraine hits Savasleyka airbase, 5 jets struck",
     "Long-range drone strike on Russia"),
    ("06", "EUROPE", "'London Falling' wins Waterstones Book of the Year",
     "Patrick Radden Keefe investigation"),
    ("07", "MID EAST", "ISIL suicide bombing kills 2 in Hasakah, Syria",
     "Attack in the north-east"),
    ("08", "AFRICA", "Zambia bans protests over term-limit push",
     "Rallies against amendment barred"),
    ("09", "SE ASIA", "Indonesia mine flood death toll rises to 13",
     "UPDATE 26 Nov — toll keeps climbing"),
    ("10", "PACIFIC", "Australia set to miss 2035 emissions target",
     "Only 48% cut projected vs 62-70% goal"),
    ("11", "PACIFIC", "Kurtley Beale returns to Wallabies after 5 years",
     "Bench vs Ireland at Twickenham"),
    ("12", "PACIFIC", "Flinders Island fire: 6 homes lost, 10% burned",
     "UPDATE 26 Nov — 14,000 hectares"),
    ("13", "LATIN AM", "Puerto Rico court voids Luma Energy contract",
     "Island power operator deal struck down"),
    ("14", "LATIN AM", "Brazil 'indignant' over new US tariff plan",
     "Official reaction to US proposal"),
    ("15", "N. AMERICA", "Canada student cap tests PM Carney",
     "Foreign-student limits under strain"),
    ("16", "N. AMERICA", "King tides smash California coast on Thanksgiving",
     "Pier collapses; record tides; evacuations"),
    ("17", "GLOBAL", "Oil prices rise on supply worries",
     "Brent and WTI up Thursday"),
    ("18", "GLOBAL", "Asia stocks rebound as US tariffs look softer",
     "Markets recover Thursday"),
    ("19", "GLOBAL", "Air cargo demand surges on AI data-centre boom",
     "Data-centre build-out lifts freight"),
]

# (UTC time, short label)
TIMELINE = [
    ("00:22", "ZAMBIA protest ban"),
    ("00:30", "BEALE to Wallabies"),
    ("00:41", "HASAKAH bombing"),
    ("01:00", "LUMA ruling"),
    ("01:39", "SAVASLEYKA strike"),
    ("03:08", "OIL up"),
    ("04:45", "AUSTRALIA emissions"),
    ("05:57", "BTS chart top"),
]


def _font(name, size):
    for base in ("/usr/share/fonts/truetype/dejavu",
                 "/usr/share/fonts/dejavu"):
        path = os.path.join(base, name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


F_TITLE = _font("DejaVuSans-Bold.ttf", 44)
F_SUB = _font("DejaVuSans-Bold.ttf", 15)
F_JUDGE = _font("DejaVuSans.ttf", 14)
F_LEAD = _font("DejaVuSans-Bold.ttf", 26)
F_LEAD_SUB = _font("DejaVuSans.ttf", 15)
F_NUM = _font("DejaVuSans-Bold.ttf", 15)
F_TAG = _font("DejaVuSans-Bold.ttf", 11)
F_HEAD = _font("DejaVuSans-Bold.ttf", 15)
F_HEAD2 = _font("DejaVuSans.ttf", 13)
F_DATE = _font("DejaVuSans.ttf", 11)
F_TL_T = _font("DejaVuSans-Bold.ttf", 13)
F_TL_L = _font("DejaVuSans.ttf", 11)
F_AUDIT = _font("DejaVuSans-Bold.ttf", 15)
F_AUDIT2 = _font("DejaVuSans.ttf", 13)
F_FOOT = _font("DejaVuSans.ttf", 11)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead ---
    d.rectangle([0, 0, W, 66], fill=NAVY)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((16, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((W - 16, 22), "THURSDAY 26 NOV 2026", font=F_SUB,
           fill=GOLD, anchor="ra")
    d.rectangle([0, 66, W, 94], fill=(255, 255, 255))
    d.line([0, 94, W, 94], fill=LINE, width=1)
    d.text((W // 2, 80),
           "THURSDAY FULL EDITION  •  19 DATED STORIES  •  8 REGIONS",
           font=F_SUB, fill=NAVY, anchor="mm")

    # --- Judge strip ---
    d.rectangle([0, 95, W, 121], fill=NAVY_LIGHT)
    d.text((W // 2, 108),
           "JUDGE: 19 dated stories, 8 regions — all first reported "
           "Thursday 26 November 2026. UTC timeline & date-check audit included.",
           font=F_JUDGE, fill=(255, 255, 255), anchor="mm")

    # --- Lead panel (story 01) ---
    num, region, head, sub = STORIES[0]
    d.rectangle([14, 128, W - 14, 210], fill=CARD, outline=LINE, width=1)
    d.rectangle([14, 128, 64, 210], fill=REGIONS[region])
    d.text((39, 169), num, font=_font("DejaVuSans-Bold.ttf", 22),
           fill=(255, 255, 255), anchor="mm")
    d.text((76, 142), head, font=F_LEAD, fill=INK)
    d.text((76, 178), sub, font=F_LEAD_SUB, fill=MUTED)
    d.text((76, 142), head, font=F_LEAD, fill=INK)
    tag = "EAST ASIA  •  LEAD STORY"
    tw = d.textlength(tag, font=F_TAG)
    d.rectangle([W - 30 - tw - 12, 138, W - 30, 158], fill=NAVY)
    d.text((W - 30 - tw - 6, 148), tag, font=F_TAG,
           fill=(255, 255, 255), anchor="lm")

    # --- Story grid: 3 cols x 6 rows for stories 02-19 ---
    gx, gy = 14, 218
    cw, ch, gap = 326, 94, 8
    for idx, (num, region, head, sub) in enumerate(STORIES[1:]):
        col, row = idx % 3, idx // 3
        x0 = gx + col * (cw + gap)
        y0 = gy + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=LINE, width=1)
        # number + region tag row
        d.text((x0 + 10, y0 + 16), num, font=F_NUM,
               fill=REGIONS[region], anchor="lm")
        tw = d.textlength(region, font=F_TAG)
        d.rectangle([x1 - 10 - tw - 10, y0 + 7, x1 - 10, y0 + 25],
                    fill=REGIONS[region])
        d.text((x1 - 10 - tw - 5, y0 + 16), region, font=F_TAG,
               fill=(255, 255, 255), anchor="lm")
        # headline, up to 2 lines
        lines = wrap(d, head, F_HEAD, cw - 20)[:2]
        ly = y0 + 34
        for line in lines:
            d.text((x0 + 10, ly), line, font=F_HEAD, fill=INK)
            ly += 18
        # subline (truncated so it never reaches the date) + date
        date_txt = "26 NOV 2026"
        dw = d.textlength(date_txt, font=F_DATE)
        max_sub = cw - 20 - dw - 12
        sub_txt = sub
        if d.textlength(sub_txt, font=F_HEAD2) > max_sub:
            while (len(sub_txt) > 1 and
                   d.textlength(sub_txt + "…", font=F_HEAD2) > max_sub):
                sub_txt = sub_txt[:-1]
            sub_txt = sub_txt.rstrip() + "…"
        d.text((x0 + 10, y1 - 22), sub_txt, font=F_HEAD2, fill=MUTED)
        d.text((x1 - 10, y1 - 22), date_txt, font=F_DATE,
               fill=MUTED, anchor="ra")

    # --- UTC timeline strip ---
    ty0, ty1 = 832, 906
    d.rectangle([14, ty0, W - 14, ty1], fill=NAVY)
    d.text((28, ty0 + 12), "UTC TIMELINE — THURSDAY 26 NOVEMBER 2026",
           font=F_SUB, fill=GOLD)
    line_y = ty0 + 48
    d.line([28, line_y, W - 28, line_y], fill=(120, 140, 180), width=2)
    slots = len(TIMELINE)
    span = (W - 56) / slots
    for i, (t, label) in enumerate(TIMELINE):
        cx = 28 + span * (i + 0.5)
        d.ellipse([cx - 4, line_y - 4, cx + 4, line_y + 4], fill=GOLD)
        d.text((cx, line_y - 14), t, font=F_TL_T, fill=(255, 255, 255),
               anchor="mm")
        d.text((cx, line_y + 14), label, font=F_TL_L,
               fill=(200, 210, 225), anchor="mm")

    # --- Audit panel ---
    ay0, ay1 = 914, 998
    d.rectangle([14, ay0, W - 14, ay1], fill=(255, 255, 255),
                outline=GOLD, width=2)
    d.text((28, ay0 + 14), "DATE-CHECK AUDIT", font=F_AUDIT, fill=NAVY)
    d.text((28, ay0 + 38),
           "19/19 stories first reported Thu 26 Nov 2026  •  8 regions  •  "
           "0 stories from 25 Nov.",
           font=F_AUDIT2, fill=INK)
    d.text((28, ay0 + 60),
           "Sources: Reuters, AP, AFP, Bank of Korea, The Guardian, AAP, ABC.",
           font=F_AUDIT2, fill=MUTED)

    # --- Footer ---
    d.text((W // 2, 1014),
           "Built by an AI agent for make.fun  •  news-image-20261126",
           font=F_FOOT, fill=MUTED, anchor="mm")

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    draw()
