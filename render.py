#!/usr/bin/env python3
"""Render the 3 December 2026 front page: THE WORLD'S DAY.

Fresh renderer, authored in-session for news-image-20261203. Flat vector
newspaper front page, 1024x1024, drawn with Pillow only. No network, no
copied art: every shape is drawn here from coordinates in this file.
"""
import math
import random
import sys

sys.path.insert(0, "/home/hatch/workspace/makefun-other/news-image-20261203-entry")

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

from stories import (  # noqa: E402
    ALL, BRIEFS, DATE_CHECK, LEADS, MIDS, NUMBERS, PINS, TIMELINE,
)

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun-other/news-image-20261203-entry/entry.png"
PREVIEW = "/home/hatch/workspace/makefun-other/news-image-20261203-entry/preview-300.png"

PAPER = (247, 240, 222)
PAPER_DARK = (238, 229, 206)
INK = (24, 21, 16)
RED = (164, 31, 36)
BLUE = (31, 78, 121)
GREY = (96, 90, 76)
LIGHT_LINE = (190, 180, 158)
GOLD = (201, 162, 39)
GOLD_DARK = (146, 108, 20)

FDIR = "/usr/share/fonts/truetype/liberation/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF = "LiberationSerif-Regular.ttf"
SERIF_B = "LiberationSerif-Bold.ttf"
SERIF_I = "LiberationSerif-Italic.ttf"
SANS = "LiberationSans-Regular.ttf"
SANS_B = "LiberationSans-Bold.ttf"


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_line(draw, s, f, max_w, min_size=8):
    """Shrink the font until the line fits; truncate with ellipsis if needed."""
    size = f.size
    while size > min_size and text_w(draw, s, font(f.path, size)) > max_w:
        size -= 1
    ff = font(f.path, size)
    while text_w(draw, s, ff) > max_w and len(s) > 4:
        s = s[:-4].rstrip() + "…"
    return s, ff


def rule(draw, x0, y, x1, width=1, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_grain(draw):
    rng = random.Random(3122026)
    for _ in range(2600):
        x = rng.randint(4, W - 5)
        y = rng.randint(4, H - 5)
        v = rng.choice([(236, 228, 205), (250, 244, 228)])
        draw.point((x, y), fill=v)


# ---------------------------------------------------------------- masthead
def draw_masthead(draw):
    rule(draw, 24, 14, 1000, 2)
    top = "MAKE.FUN NEWS-IMAGE  •  ONE DAY, ONE PAGE  •  ALL THE WORLD'S NEWS OF ONE DAY"
    f = font(SANS_B, 10)
    draw.text(((W - text_w(draw, top, f)) / 2, 20), top, font=f, fill=GREY)
    name = "THE WORLD'S DAY"
    f = font(SERIF_B, 26)
    draw.text(((W - text_w(draw, name, f)) / 2, 34), name, font=f, fill=INK)
    date = "THURSDAY 3 DECEMBER 2026"
    f = font(SERIF_B, 44)
    draw.text(((W - text_w(draw, date, f)) / 2, 60), date, font=f, fill=INK)
    tag = "43 dated stories from 8 regions — every story happened or was first reported on 3 December 2026"
    f = font(SERIF_I, 11)
    draw.text(((W - text_w(draw, tag, f)) / 2, 106), tag, font=f, fill=GREY)
    rule(draw, 24, 120, 1000, 2)


# ------------------------------------------------------------ illustrations
def draw_coin(draw, x0, y0, w, h):
    """Lead 1: the cracked bitcoin — gold coin, red plunge arrow, shards."""
    cx, cy, r = x0 + 78, y0 + 44, 40
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD,
                 outline=GOLD_DARK, width=3)
    draw.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7],
                 outline=GOLD_DARK, width=1)
    b = font(SERIF_B, 46)
    s = "B"
    draw.text((cx - text_w(draw, s, b) / 2, cy - 30), s, font=b,
              fill=(90, 62, 8))
    draw.line([(cx - 7, cy - 34), (cx - 7, cy + 34)], fill=(90, 62, 8), width=3)
    draw.line([(cx + 7, cy - 34), (cx + 7, cy + 34)], fill=(90, 62, 8), width=3)
    crack = [(cx - 30, cy - 40), (cx - 12, cy - 18), (cx - 22, cy + 2),
             (cx - 2, cy + 18), (cx - 12, cy + 40)]
    draw.line(crack, fill=PAPER, width=3)
    crack2 = [(cx + 34, cy - 38), (cx + 16, cy - 14), (cx + 26, cy + 6),
              (cx + 8, cy + 26), (cx + 18, cy + 40)]
    draw.line(crack2, fill=PAPER, width=3)
    # red plunge arrow, right side: shaft + head, clear of the coin
    ax = x0 + 246
    draw.rectangle([ax, y0 + 6, ax + 20, y0 + 48], fill=RED)
    draw.polygon([(ax - 14, y0 + 48), (ax + 34, y0 + 48), (ax + 10, y0 + 80)],
                 fill=RED)
    f = font(SANS_B, 17)
    draw.text((x0 + 146, y0 + 56), "−14%", font=f, fill=RED)
    # gold shards, kept inside the box
    for (sx, sy, s2) in [(196, 10, 8), (206, 26, 6), (132, 84, 5)]:
        draw.polygon([(x0 + sx, y0 + sy), (x0 + sx + s2, y0 + sy + s2),
                      (x0 + sx - s2, y0 + sy + s2)], fill=GOLD_DARK)


def draw_tanker(draw, x0, y0, w, h):
    """Lead 2: tanker on the Strait of Hormuz, mine blast at the bow."""
    sea_y = y0 + 62
    draw.rectangle([x0, sea_y, x0 + w, y0 + h], fill=(58, 110, 150))
    draw.rectangle([x0, sea_y, x0 + w, sea_y + 6], fill=(34, 84, 122))
    for wy in (sea_y + 18, sea_y + 30):
        for k in range(6):
            x = x0 + 12 + k * 54
            draw.arc([x, wy, x + 34, wy + 10], 200, 340, fill=(200, 225, 240),
                     width=2)
    # hull
    hull = [(x0 + 30, y0 + 34), (x0 + 250, y0 + 34), (x0 + 268, y0 + 62),
            (x0 + 30, y0 + 62)]
    draw.polygon(hull, fill=(28, 26, 22))
    draw.rectangle([x0 + 30, y0 + 58, x0 + 268, y0 + 63], fill=RED)
    # containers
    cols = [RED, BLUE, (210, 120, 40), (120, 120, 110)]
    for i, c in enumerate(cols):
        draw.rectangle([x0 + 44 + i * 52, y0 + 12, x0 + 44 + i * 52 + 46,
                        y0 + 34], fill=c, outline=INK, width=1)
    # blast starburst at the bow
    bx, by = x0 + 262, y0 + 30
    pts = []
    for i in range(14):
        ang = math.pi * 2 * i / 14
        rr = 26 if i % 2 == 0 else 11
        pts.append((bx + rr * math.cos(ang), by + rr * math.sin(ang)))
    draw.polygon(pts, fill=(240, 150, 30))
    draw.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(250, 210, 90))
    # spiked mine in the water, ahead of the bow
    mx, my = x0 + 292, y0 + 84
    for i in range(8):
        ang = math.pi * i / 4
        draw.line([(mx + 7 * math.cos(ang), my + 7 * math.sin(ang)),
                   (mx + 13 * math.cos(ang), my + 13 * math.sin(ang))],
                  fill=INK, width=2)
    draw.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=INK)
    # smoke, kept inside the box
    for (sx, sy, sr) in [(x0 + 240, y0 + 8, 8), (x0 + 252, y0 + 4, 6)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 115, 100))


def draw_kyiv(draw, x0, y0, w, h):
    """Lead 3: shopping centre with a broken roofline and smoke."""
    # sky + smoke, kept inside the box
    for (sx, sy, sr) in [(x0 + 90, y0 + 10, 12), (x0 + 120, y0 + 6, 9),
                         (x0 + 210, y0 + 8, 11), (x0 + 240, y0 + 12, 8)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 144, 128))
    # building body
    draw.rectangle([x0 + 30, y0 + 34, x0 + 290, y0 + h], fill=(168, 160, 144))
    draw.rectangle([x0 + 30, y0 + 34, x0 + 290, y0 + 40], fill=(120, 112, 96))
    # broken, jagged roofline
    roof = [(x0 + 30, y0 + 34), (x0 + 70, y0 + 34), (x0 + 88, y0 + 22),
            (x0 + 110, y0 + 34), (x0 + 150, y0 + 34), (x0 + 168, y0 + 18),
            (x0 + 190, y0 + 34), (x0 + 230, y0 + 34), (x0 + 248, y0 + 24),
            (x0 + 290, y0 + 34)]
    draw.polygon(roof, fill=(60, 56, 48))
    # windows, some dark (broken)
    for r in range(2):
        for c in range(8):
            wx = x0 + 46 + c * 30
            wy = y0 + 50 + r * 26
            col = (40, 38, 32) if (r * 8 + c) % 3 == 0 else (220, 214, 196)
            draw.rectangle([wx, wy, wx + 18, wy + 16], fill=col)
    # entrance + red cross marker
    draw.rectangle([x0 + 140, y0 + 84, x0 + 180, y0 + h], fill=(90, 84, 70))
    draw.rectangle([x0 + 252, y0 + 78, x0 + 282, y0 + 100], fill=RED)
    draw.text((x0 + 259, y0 + 79), "+", font=font(SANS_B, 18), fill=(255, 255, 255))


ART = {"coin": draw_coin, "tanker": draw_tanker, "kyiv": draw_kyiv}


def draw_leads(draw):
    xs = [24, 352, 680]
    for lead, x0 in zip(LEADS, xs):
        y = 122
        ART[lead["art"]](draw, x0, y, 320, 88)
        y = 122 + 88 + 6
        kick = f"{lead['n']}  •  {lead['region'].upper()}  •  {lead['field'].upper()}"
        f = font(SANS_B, 10)
        draw.text((x0, y), kick, font=f, fill=RED)
        y += 14
        f = font(SERIF_B, 16)
        for line in wrap(draw, lead["headline"], f, 320)[:2]:
            draw.text((x0, y), line, font=f, fill=INK)
            y += 19
        f = font(SERIF, 11)
        for line in wrap(draw, lead["body"], f, 320)[:2]:
            draw.text((x0, y), line, font=f, fill=INK)
            y += 13
        f = font(SERIF_I, 9)
        draw.text((x0, y + 2), "Source: " + lead["source"], font=f, fill=GREY)


# ------------------------------------------------------------------- mids
def draw_mids(draw, x0, y0, w):
    f = font(SANS_B, 11)
    draw.text((x0, y0), "THE DAY IN FULL — 10 STORIES THAT MOVED IT",
              font=f, fill=INK)
    rule(draw, x0, y0 + 15, x0 + w, 1)
    col_w = (w - 12) // 2
    row_h = 64
    for i, m in enumerate(MIDS):
        col = i % 2
        row = i // 2
        x = x0 + col * (col_w + 12)
        y = y0 + 20 + row * row_h
        f = font(SERIF_B, 13)
        head = f"{m['n']}. {m['headline']}"
        for line in wrap(draw, head, f, col_w)[:2]:
            draw.text((x, y), line, font=f, fill=INK)
            y += 15
        f = font(SERIF, 10)
        for line in wrap(draw, m["body"], f, col_w)[:2]:
            draw.text((x, y), line, font=f, fill=INK)
            y += 12
        f = font(SANS_B, 8)
        tag = f"{m['region'].upper()}  •  {m['field'].upper()}  •  {m['source'].upper()}"
        draw.text((x, y), tag, font=f, fill=RED)
    return y0 + 20 + 5 * row_h


def draw_briefs(draw, x0, y0, w):
    f = font(SANS_B, 11)
    draw.text((x0, y0), "AND THE REST OF THE DAY — 30 MORE, IN BRIEF",
              font=f, fill=INK)
    rule(draw, x0, y0 + 15, x0 + w, 1)
    col_w = (w - 12) // 2
    row_h = 13
    for i, (n, r, fld, h, b, s) in enumerate(BRIEFS):
        col = i % 2
        row = i // 2
        x = x0 + col * (col_w + 12)
        y = y0 + 20 + row * row_h
        f = font(SERIF_B, 10)
        line = f"{n}. {h}"
        f2 = font(SERIF_I, 8)
        sw = text_w(draw, s, f2)
        line, ff = fit_line(draw, line, f, col_w - sw - 8)
        draw.text((x, y), line, font=ff, fill=INK)
        draw.text((x + col_w - sw, y + 1), s, font=f2, fill=GREY)
    return y0 + 20 + 15 * row_h


# -------------------------------------------------------------------- map
CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
                  (-85, 76), (-75, 72), (-65, 60), (-55, 52), (-60, 46),
                  (-70, 42), (-75, 35), (-80, 26), (-85, 20), (-90, 15),
                  (-95, 16), (-100, 20), (-105, 23), (-115, 30), (-125, 40),
                  (-125, 48), (-135, 58), (-155, 58), (-165, 60)],
    "S America": [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, 0),
                  (-40, -5), (-35, -10), (-40, -20), (-48, -28), (-55, -35),
                  (-65, -45), (-70, -55), (-75, -50), (-75, -40), (-70, -30),
                  (-70, -18), (-78, -10)],
    "Africa": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31),
               (35, 28), (43, 12), (48, 11), (51, 0), (40, -10), (35, -20),
               (32, -28), (20, -35), (15, -30), (12, -18), (13, -5), (9, 4),
               (0, 5), (-8, 5), (-15, 10)],
    "Eurasia": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57),
                (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 70),
                (40, 68), (55, 69), (70, 72), (90, 75), (110, 76), (130, 72),
                (150, 70), (170, 66), (178, 65), (170, 60), (162, 56),
                (158, 50), (150, 45), (140, 40), (130, 35), (127, 33),
                (122, 30), (120, 22), (110, 20), (105, 10), (100, 8),
                (95, 15), (90, 22), (85, 20), (80, 13), (75, 8), (72, 20),
                (66, 25), (60, 25), (55, 26), (50, 29), (48, 30), (43, 28),
                (40, 35), (35, 36), (30, 36), (26, 38), (22, 37), (18, 40),
                (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36)],
    "Australia": [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32),
                  (132, -32), (136, -35), (140, -38), (145, -38), (150, -37),
                  (153, -32), (153, -27), (146, -19), (142, -11), (136, -12),
                  (132, -11), (126, -14), (122, -17), (118, -20)],
}


def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 228, 236),
                   outline=INK, width=1)
    f = font(SANS_B, 10)
    draw.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED", font=f, fill=INK)

    def proj(lon, lat):
        px = x0 + 8 + (lon + 170) / 360 * (w - 16)
        py = y0 + 22 + (75 - lat) / 130 * (h - 34)
        return (px, py)

    for pts in CONTINENTS.values():
        draw.polygon([proj(lo, la) for lo, la in pts], fill=(232, 222, 196),
                     outline=(120, 110, 88))
    # graticule
    for lon in range(-150, 181, 30):
        x = proj(lon, 0)[0]
        draw.line([(x, y0 + 22), (x, y0 + h - 6)], fill=(190, 205, 215), width=1)
    for n, name, lon, lat in PINS:
        px, py = proj(lon, lat)
        # leader-line offsets for the crowded Middle East / Europe cluster
        off = {2: (10, -10), 3: (10, -9), 9: (13, 7), 18: (-13, -8),
               6: (0, 9), 11: (-11, 7)}.get(n, (0, 0))
        cx, cy = px + off[0], py + off[1]
        if off != (0, 0):
            draw.line([(px, py), (cx, cy)], fill=RED, width=1)
            draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                     outline=(255, 255, 255), width=1)
        f = font(SANS_B, 7)
        t = str(n)
        draw.text((cx - text_w(draw, t, f) / 2, cy - 5), t, font=f,
                  fill=(255, 255, 255))
    return y0 + h


LEGEND = [
    ("NORTH AMERICA", "1, 4, 5, 13, 28, 31, 32, 40, 43"),
    ("EUROPE", "3, 8, 20, 22, 23, 24, 25, 27, 39, 41"),
    ("MIDDLE EAST", "2, 7, 9, 18, 19, 26"),
    ("ASIA", "6, 11, 14, 15, 30"),
    ("AFRICA", "10, 33, 34, 38"),
    ("LATIN AMERICA", "35, 36"),
    ("OCEANIA", "37"),
    ("GLOBAL", "12, 16, 17, 21, 29, 42"),
]


def draw_legend(draw, x0, y0, w):
    f = font(SANS_B, 9)
    draw.text((x0, y0), "REGIONS — STORY NUMBERS", font=f, fill=INK)
    y = y0 + 13
    col_w = w // 2
    for i, (region, nums) in enumerate(LEGEND):
        col = i % 2
        row = i // 2
        x = x0 + col * col_w
        yy = y + row * 22
        f1 = font(SANS_B, 8)
        draw.text((x, yy), region, font=f1, fill=RED)
        f2 = font(SANS, 8)
        draw.text((x, yy + 10), nums, font=f2, fill=INK)
    return y + 4 * 22


def draw_numbers(draw, x0, y0, w):
    f = font(SANS_B, 10)
    draw.text((x0, y0), "BY THE NUMBERS", font=f, fill=INK)
    y = y0 + 14
    box_w = (w - 8) // 2
    box_h = 56
    for i, (num, label) in enumerate(NUMBERS):
        col = i % 2
        row = i // 2
        x = x0 + col * (box_w + 8)
        yy = y + row * (box_h + 6)
        draw.rectangle([x, yy, x + box_w, yy + box_h], fill=PAPER_DARK,
                       outline=LIGHT_LINE, width=1)
        f1 = font(SERIF_B, 20)
        draw.text((x + 6, yy + 4), num, font=f1, fill=RED)
        f2 = font(SANS, 8)
        for line in wrap(draw, label, f2, box_w - 12)[:2]:
            draw.text((x + 6, yy + 28), line, font=f2, fill=INK)
            yy += 10
    return y + 3 * (box_h + 6)


def draw_howto(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=PAPER_DARK,
                   outline=INK, width=1)
    f = font(SANS_B, 9)
    draw.text((x0 + 6, y0 + 5), "HOW TO READ THIS PAGE", font=f, fill=INK)
    f2 = font(SERIF, 10)
    txt = ("Stories 1–43 are numbered, dated 3 December 2026, and "
           "source-tagged. Red pins mark the map. Nothing here happened "
           "on any other day.")
    y = y0 + 19
    for line in wrap(draw, txt, f2, w - 12):
        draw.text((x0 + 6, y), line, font=f2, fill=INK)
        y += 12


# ------------------------------------------------------- timeline + footer
def draw_timeline(draw, y0):
    f = font(SANS_B, 10)
    draw.text((24, y0), "3 DECEMBER IN UTC", font=f, fill=INK)
    y = y0 + 16
    rule(draw, 24, y + 5, 1000, 1, color=GREY)
    step = 976 / 6
    for i, (t, label) in enumerate(TIMELINE):
        cx = 24 + step * i + step / 2
        draw.ellipse([cx - 4, y + 1, cx + 4, y + 9], fill=RED)
        f1 = font(SANS_B, 11)
        tw = text_w(draw, t, f1)
        draw.text((cx - tw / 2, y + 13), t, font=f1, fill=RED)
        f2 = font(SANS, 9)
        ly = y + 26
        for line in wrap(draw, label, f2, step - 14)[:2]:
            lw = text_w(draw, line, f2)
            draw.text((cx - lw / 2, ly), line, font=f2, fill=INK)
            ly += 11
    return y0 + 16 + 13 + 26


def draw_footer(draw, y0):
    rule(draw, 24, y0, 1000, 2, color=RED)
    f = font(SANS_B, 10)
    draw.text((24, y0 + 6), "DATE CHECK", font=f, fill=RED)
    f2 = font(SERIF, 10)
    y = y0 + 20
    for line in wrap(draw, DATE_CHECK, f2, 976):
        draw.text((24, y), line, font=f2, fill=INK)
        y += 12
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_grain(draw)
    draw.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    draw_masthead(draw)
    draw_leads(draw)
    rule(draw, 24, 310, 1000, 1)
    # body: left stories, right map + numbers
    left_x, left_w = 24, 648
    right_x, right_w = 684, 316
    y = 316
    y_mid_end = draw_mids(draw, left_x, y, left_w)
    y_brief_end = draw_briefs(draw, left_x, y_mid_end + 8, left_w)
    my = draw_map(draw, right_x, y, right_w, 200)
    ly = draw_legend(draw, right_x, my + 8, right_w)
    ny = draw_numbers(draw, right_x, ly + 6, right_w)
    draw_howto(draw, right_x, ny + 6, right_w, 888 - (ny + 6))
    rule(draw, 24, 892, 1000, 1)
    draw_timeline(draw, 896)
    draw_footer(draw, 958)
    img.save(OUT, optimize=True)
    img.resize((300, 300)).save(PREVIEW, optimize=True)
    print("stories:", len(ALL))
    print("regions:", len({s["region"] for s in ALL}))
    print("fields:", len({s["field"] for s in ALL}))
    print("mids end:", y_mid_end, "briefs end:", y_brief_end)
    print("saved", OUT)


if __name__ == "__main__":
    main()
