"""Draw the one-image summary of Thursday 3 December 2026 world news.

Layout (1024 x 1024), modelled on the winning entries of this daily
series: a numbers strip under the header, region colour bands, a
UTC timeline of reported-at times, thirteen scene cards (three big
ones with a "why it matters" line, then ten smaller ones, numbered
1-13), a numbered text list that brings the total to 36 stories
across 7 regions, a real-coastline world map with an enlarged
Europe inset, and a box that names the stories checked and
excluded as not-3-December news.

Every pictured card is a drawn scene of its story (not an icon),
carries its sources, and carries an honesty badge: CONFIRMED for
two or more independent outlets, OFFICIAL when the source is the
body itself, REPORTED for a single outlet's report.  Card bodies
are written as complete mini-articles - what happened, with the
key numbers - and are never cut off with an ellipsis.

Map: the coastlines come from real Natural Earth 50m land
polygons (see land_data.py) instead of hand-drawn shapes, pins are
dark discs with white numbers, and Europe - the densest cluster -
gets its own enlarged inset panel, newspaper style, where the
European stories carry their numbers.  On the main map those
stories are plain dots.
"""

import math

from PIL import Image, ImageDraw, ImageFont

from day_data import EXCLUDED, LIST, MID, NUMBER_STRIP, REGIONS, TIMELINE, TOP
from land_data import LAND_RINGS

W = H = 1024
BG = (10, 20, 38)
PANEL = (18, 34, 58)
PANEL2 = (24, 44, 74)
INK = (238, 242, 248)
MUTED = (168, 182, 200)
LINE = (70, 95, 130)
OCEAN = (13, 30, 52)
LAND = (74, 110, 152)
LAND_EDGE = (122, 162, 206)
ACCENT = (240, 195, 60)
TAGRED = (178, 40, 40)

BADGE_COLORS = {
    "CONFIRMED": (43, 138, 78),
    "OFFICIAL": (48, 108, 188),
    "REPORTED": (198, 122, 38),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


B = "DejaVuSans-Bold.ttf"
R = "DejaVuSans.ttf"


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading=4, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    step = fnt.size + leading
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += step
    return y


def badge_chip(draw, x_right, y, label):
    """Honesty badge, right-aligned at (x_right, y). Returns width."""
    fnt = font(B, 8)
    w = int(draw.textlength(label, font=fnt)) + 12
    draw.rectangle([x_right - w, y, x_right, y + 13], fill=BADGE_COLORS[label])
    draw.text((x_right - w + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return w


def tag_chip(draw, x_right, y, text):
    """Red kicker tag on a scene, right-aligned at (x_right, y)."""
    fnt = font(B, 9)
    w = int(draw.textlength(text, font=fnt)) + 12
    draw.rectangle([x_right - w, y, x_right, y + 15], fill=TAGRED)
    draw.text((x_right - w + 6, y + 2), text, font=fnt, fill=(255, 255, 255))
    return w


def figure(draw, cx, base, s, col):
    """A tiny standing person: head at top, body down to base."""
    draw.ellipse([cx - 2 * s / 2, base - 11 * s, cx + 2 * s / 2, base - 7 * s], fill=col)
    draw.line([cx, base - 7 * s, cx, base - 2 * s], fill=col, width=max(1, int(s)))
    draw.line([cx, base - 2 * s, cx - 2 * s, base], fill=col, width=max(1, int(s)))
    draw.line([cx, base - 2 * s, cx + 2 * s, base], fill=col, width=max(1, int(s)))


# ---------------------------------------------------------------- scenes
def scene(draw, kind, box):
    """A drawn scene of the story (not an icon) inside box."""
    x0, y0, x1, y1 = box
    sky = {
        "kyiv": (52, 62, 92), "tanker": (30, 70, 105), "chip": (40, 48, 88),
        "ballot": (70, 80, 110), "thermo": (95, 55, 45), "flood": (35, 80, 95),
        "shield": (45, 70, 110), "folder": (80, 70, 55), "medal": (85, 75, 40),
        "gavel": (75, 60, 45), "jet": (40, 75, 115), "flags": (90, 50, 50),
        "parliament": (62, 56, 98),
    }.get(kind, (50, 60, 85))
    draw.rectangle(box, fill=sky)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = x1 - x0, y1 - y0
    ground = y1 - max(4, h // 8)
    if kind == "kyiv":  # shopping centre, hit roof, smoke, street below
        for i, bh in enumerate((0.55, 0.82, 0.65)):
            bx = x0 + int(w * 0.06) + i * (w // 3)
            bw = int(w * 0.24)
            draw.rectangle([bx, y1 - int(h * bh), bx + bw, ground], fill=(25, 30, 45))
            for wy in range(y1 - int(h * bh) + 6, ground - 8, 13):
                for wx in range(bx + 4, bx + bw - 6, 13):
                    if (wx + wy) % 3:
                        draw.rectangle([wx, wy, wx + 5, wy + 4], fill=(240, 200, 90))
        draw.polygon([(cx - 11, y0 + int(h * 0.18)), (cx + 20, y0 + int(h * 0.38)),
                      (cx - 3, y0 + int(h * 0.48))], fill=(235, 90, 40))
        draw.polygon([(cx - 4, y0 + int(h * 0.26)), (cx + 10, y0 + int(h * 0.4)),
                      (cx, y0 + int(h * 0.46))], fill=(250, 180, 60))
        for r in (14, 22, 31):
            draw.ellipse([cx + 8 - r // 2, y0 + 2, cx + 8 + r // 2, y0 + 2 + r // 2],
                         fill=(95, 100, 112))
        draw.rectangle([x0, ground, x1, y1], fill=(16, 20, 30))
        for i, cxx in enumerate((x0 + int(w * 0.2), x0 + int(w * 0.72))):
            draw.rectangle([cxx, ground + 1, cxx + int(w * 0.09), ground + 5], fill=(150, 60, 50))
            draw.rectangle([cxx + 3, ground - 2, cxx + int(w * 0.06), ground + 1], fill=(170, 180, 195))
    elif kind == "tanker":  # a tanker ablaze, a sea mine in its path
        sea = y0 + int(h * 0.52)
        draw.rectangle([x0, sea, x1, y1], fill=(20, 55, 90))
        deck = sea - int(h * 0.1)
        draw.polygon([(x0 + int(w * 0.05), deck), (x1 - int(w * 0.3), deck),
                      (x1 - int(w * 0.36), y1 - 4), (x0 + int(w * 0.12), y1 - 4)],
                     fill=(32, 34, 42))
        draw.rectangle([x0 + int(w * 0.08), deck - int(h * 0.16), x0 + int(w * 0.2),
                        deck], fill=(150, 150, 158))
        draw.rectangle([x0 + int(w * 0.11), deck - int(h * 0.24), x0 + int(w * 0.17),
                        deck - int(h * 0.16)], fill=(150, 150, 158))
        for i in range(3):
            bx = x0 + int(w * (0.26 + 0.13 * i))
            draw.rectangle([bx, deck - int(h * 0.13), bx + int(w * 0.11), deck],
                           fill=(70, 110, 150) if i % 2 else (150, 90, 60))
        fx = cx + int(w * 0.02)
        draw.polygon([(fx - int(w * 0.045), deck), (fx + int(w * 0.05), deck - int(h * 0.3)),
                      (fx + int(w * 0.01), deck - int(h * 0.12)), (fx + int(w * 0.07), deck),
                      ], fill=(240, 110, 35))
        draw.polygon([(fx - int(w * 0.02), deck), (fx + int(w * 0.025), deck - int(h * 0.2)),
                      (fx + int(w * 0.045), deck)], fill=(250, 180, 60))
        for r in (12, 20, 29):
            draw.ellipse([fx + 8 - r // 2, y0 + 2, fx + 8 + r // 2, y0 + 2 + r // 2],
                         fill=(95, 100, 115))
        mx, my = x1 - int(w * 0.13), sea + (y1 - sea) // 2 + 2
        draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(16, 20, 28))
        for a in range(0, 360, 45):
            px = mx + int(11 * math.cos(math.radians(a)))
            py = my + int(11 * math.sin(math.radians(a)))
            draw.line([mx, my, px, py], fill=(16, 20, 28), width=2)
        draw.line([mx - 16, my - 12, mx - 8, my - 7], fill=(230, 90, 60), width=2)
        for i in range(3):
            draw.arc([x0 + 12 + i * int(w * 0.2), y1 - 11, x0 + 44 + i * int(w * 0.2), y1 - 2],
                     0, 180, fill=(140, 190, 230), width=1)
    elif kind == "chip":  # capitol dome, hearing table, a big chip
        draw.rectangle([x0 + int(w * 0.06), ground - 4, x0 + int(w * 0.52), ground], fill=(28, 34, 55))
        for i in range(5):
            cxx = x0 + int(w * 0.1) + i * int(w * 0.08)
            draw.rectangle([cxx, ground - int(h * 0.34), cxx + 3, ground - 4], fill=(190, 196, 208))
        draw.pieslice([cx - int(w * 0.24), ground - int(h * 0.78), cx - int(w * 0.02),
                       ground - int(h * 0.1)], 180, 360, fill=(200, 205, 215))
        draw.rectangle([cx - int(w * 0.145), ground - int(h * 0.52), cx - int(w * 0.115),
                        ground - int(h * 0.34)], fill=(200, 205, 215))
        hx0, hy0 = cx + int(w * 0.02), y0 + int(h * 0.12)
        hx1, hy1 = hx0 + int(w * 0.34), hy0 + int(h * 0.62)
        draw.rectangle([hx0, hy0, hx1, hy1], outline=(90, 230, 200), width=3)
        draw.rectangle([hx0 + int(w * 0.08), hy0 + int(h * 0.16), hx1 - int(w * 0.08),
                        hy1 - int(h * 0.16)], fill=(90, 230, 200))
        for fx in range(hx0 + 7, hx1 - 5, 13):
            draw.line([fx, hy0 - 5, fx, hy0], fill=(90, 230, 200), width=2)
            draw.line([fx, hy1, fx, hy1 + 5], fill=(90, 230, 200), width=2)
        for fx in range(hy0 + 7, hy1 - 5, 13):
            draw.line([hx0 - 5, fx, hx0, fx], fill=(90, 230, 200), width=2)
            draw.line([hx1, fx, hx1 + 5, fx], fill=(90, 230, 200), width=2)
        draw.rectangle([x0 + int(w * 0.55), ground - int(h * 0.12), x1 - int(w * 0.05),
                        ground - 2], fill=(24, 28, 40))
        for i in range(4):
            hx = x0 + int(w * (0.6 + 0.09 * i))
            draw.ellipse([hx - 4, ground - int(h * 0.24), hx + 4, ground - int(h * 0.24) + 8],
                         fill=(215, 220, 230))
            draw.rectangle([hx - 5, ground - int(h * 0.15), hx + 5, ground - int(h * 0.12)],
                           fill=(215, 220, 230))
    elif kind == "ballot":  # parliament block, a ballot box, two groups parting
        bx0, bx1 = x0 + int(w * 0.26), x1 - int(w * 0.26)
        by1 = y0 + int(h * 0.46)
        draw.rectangle([bx0, y0 + int(h * 0.16), bx1, by1], fill=(196, 188, 170))
        draw.rectangle([bx0 - 4, y0 + int(h * 0.1), bx1 + 4, y0 + int(h * 0.16)], fill=(150, 140, 120))
        for i in range(9):
            vx = bx0 + 5 + i * ((bx1 - bx0 - 8) // 9)
            draw.line([vx, y0 + int(h * 0.2), vx, by1 - 3], fill=(110, 102, 88), width=2)
        draw.rectangle([cx - int(w * 0.07), y1 - int(h * 0.34), cx + int(w * 0.07), y1 - 3],
                       fill=(52, 58, 72))
        draw.rectangle([cx - int(w * 0.05), y1 - int(h * 0.34), cx + int(w * 0.05),
                        y1 - int(h * 0.34) + 3], fill=(10, 12, 18))
        draw.polygon([(cx - 7, y1 - int(h * 0.52)), (cx + 7, y1 - int(h * 0.52)),
                      (cx + 4, y1 - int(h * 0.36)), (cx - 4, y1 - int(h * 0.36))],
                     fill=(238, 240, 244))
        draw.line([cx - 4, y1 - int(h * 0.44), cx - 1, y1 - int(h * 0.4)],
                  fill=(90, 220, 120), width=2)
        draw.line([cx - 1, y1 - int(h * 0.4), cx + 5, y1 - int(h * 0.48)],
                  fill=(90, 220, 120), width=2)
        for i in range(3):
            figure(draw, x0 + int(w * (0.07 + 0.07 * i)), y1 - 2, max(1.3, h / 30),
                   (240, 200, 110))
            figure(draw, x1 - int(w * (0.07 + 0.07 * i)), y1 - 2, max(1.3, h / 30),
                   (130, 200, 240))
    elif kind == "thermo":  # hot sea, sun, a thermometer rising from the waves
        draw.ellipse([x0 + int(w * 0.05), y0 + 4, x0 + int(w * 0.05) + max(12, h // 3),
                      y0 + 4 + max(12, h // 3)], fill=(250, 180, 60))
        sea = y0 + int(h * 0.55)
        draw.rectangle([x0, sea, x1, y1], fill=(30, 100, 160))
        for i in range(4):
            draw.arc([x0 + 8 + i * int(w * 0.16), sea + 4, x0 + 34 + i * int(w * 0.16),
                      sea + 13], 0, 180, fill=(170, 220, 245), width=2)
        draw.ellipse([cx - 8, y1 - int(h * 0.24), cx + 8, y1 - int(h * 0.24) + 16],
                     fill=(235, 80, 50))
        draw.rectangle([cx - 3, y0 + int(h * 0.14), cx + 3, y1 - int(h * 0.24) + 8],
                       fill=(235, 80, 50))
        draw.rectangle([cx - 5, y0 + int(h * 0.1), cx + 5, y0 + int(h * 0.16)],
                       outline=(230, 230, 230), width=1)
        ix = x1 - int(w * 0.2)
        draw.polygon([(ix, sea + 2), (ix + int(w * 0.1), sea - int(h * 0.16)),
                      (ix + int(w * 0.14), sea + 2)], fill=(90, 160, 90))
        draw.line([ix + int(w * 0.05), sea - int(h * 0.14), ix + int(w * 0.05), sea - 2],
                  fill=(110, 80, 50), width=2)
    elif kind == "flood":  # terraced hills, houses, water rising over both
        for i in range(3):
            ty = y0 + int(h * (0.16 + 0.14 * i))
            draw.line([x0 + 6, ty, cx + int(w * 0.1), ty], fill=(105, 150, 90), width=2)
        draw.rectangle([x0, y1 - h // 2, x1, y1], fill=(35, 110, 150))
        for hx, sc in ((x0 + int(w * 0.2), 1.0), (x1 - int(w * 0.26), 0.8)):
            hh = int(h * 0.3 * sc)
            draw.polygon([(hx - int(14 * sc), y1 - h // 2 - hh + 8), (hx, y1 - h // 2 - hh - 6),
                          (hx + int(14 * sc), y1 - h // 2 - hh + 8)], fill=(150, 100, 60))
            draw.rectangle([hx - int(10 * sc), y1 - h // 2 - hh + 8, hx + int(10 * sc),
                            y1 - h // 2 + 6], fill=(110, 75, 45))
        for i in range(3):
            draw.arc([x0 + 10 + i * int(w * 0.3), y1 - 16, x0 + 40 + i * int(w * 0.3), y1 - 6],
                     0, 180, fill=(170, 220, 245), width=2)
        draw.rectangle([cx + int(w * 0.12), y1 - h // 2 + 2, cx + int(w * 0.3),
                        y1 - h // 2 + 5], fill=(140, 105, 65))
    elif kind == "shield":  # two flags, a shield, a signing table
        for fx, cols in ((x0 + int(w * 0.16), None), (x1 - int(w * 0.16), None)):
            draw.line([fx, y0 + 5, fx, ground], fill=INK, width=2)
        fx = x0 + int(w * 0.16)
        draw.rectangle([fx, y0 + 5, fx + int(w * 0.17), y0 + 5 + int(h * 0.3)], fill=(200, 45, 55))
        draw.rectangle([fx + int(w * 0.05), y0 + 5, fx + int(w * 0.075),
                        y0 + 5 + int(h * 0.3)], fill=(245, 245, 245))
        draw.rectangle([fx, y0 + 5 + int(h * 0.12), fx + int(w * 0.17),
                        y0 + 5 + int(h * 0.18)], fill=(245, 245, 245))
        fx = x1 - int(w * 0.16)
        fw = int(w * 0.17)
        draw.rectangle([fx - fw, y0 + 5, fx, y0 + 5 + int(h * 0.3)], fill=(245, 245, 245))
        draw.rectangle([fx - fw, y0 + 5, fx - fw + fw // 3, y0 + 5 + int(h * 0.3)],
                       fill=(40, 70, 160))
        draw.rectangle([fx - fw // 3, y0 + 5, fx, y0 + 5 + int(h * 0.3)], fill=(205, 45, 55))
        draw.polygon([(cx, y0 + int(h * 0.2)), (cx + int(w * 0.07), y0 + int(h * 0.28)),
                      (cx + int(w * 0.07), cy + int(h * 0.1)), (cx, y1 - int(h * 0.22)),
                      (cx - int(w * 0.07), cy + int(h * 0.1)), (cx - int(w * 0.07),
                      y0 + int(h * 0.28))], fill=(64, 104, 158), outline=(120, 200, 250), width=3)
        draw.rectangle([x0 + int(w * 0.3), ground - 3, x1 - int(w * 0.3), ground], fill=(120, 90, 60))
        draw.rectangle([cx - int(w * 0.06), ground - int(h * 0.14), cx + int(w * 0.06),
                        ground - 3], fill=(238, 240, 244))
    elif kind == "folder":  # capitol behind, stacks of file boxes in front
        draw.rectangle([x0 + int(w * 0.04), ground - 3, x0 + int(w * 0.4), ground], fill=(28, 34, 55))
        draw.pieslice([x0 + int(w * 0.1), ground - int(h * 0.62), x0 + int(w * 0.34),
                       ground - int(h * 0.05)], 180, 360, fill=(170, 176, 188))
        for i in range(3):
            by = ground - 4 - i * int(h * 0.17)
            draw.rectangle([cx - int(w * 0.02), by - int(h * 0.16), cx + int(w * 0.3), by],
                           fill=(222, 182, 100), outline=(120, 90, 40), width=1)
            draw.rectangle([cx + int(w * 0.04), by - int(h * 0.1), cx + int(w * 0.16),
                            by - int(h * 0.05)], fill=(240, 238, 230))
            draw.line([cx + int(w * 0.19), by - int(h * 0.08), cx + int(w * 0.27),
                       by - int(h * 0.08)], fill=(120, 90, 40), width=1)
        draw.polygon([(cx + int(w * 0.34), ground), (cx + int(w * 0.44), ground - int(h * 0.3)),
                      (cx + int(w * 0.5), ground)], fill=(225, 185, 105))
        draw.rectangle([cx + int(w * 0.4), ground - int(h * 0.2), cx + int(w * 0.46),
                        ground - int(h * 0.04)], fill=(240, 238, 230))
    elif kind == "medal":  # a hall: hanging medal, rows of chairs, one tipped
        for i in range(3):
            draw.arc([x0 + int(w * (0.08 + 0.3 * i)), y0 - int(h * 0.2),
                      x0 + int(w * (0.38 + 0.3 * i)), y0 + int(h * 0.24)], 0, 180,
                     fill=(150, 60, 70), width=3)
        draw.line([cx - 6, y0 + 2, cx - 2, cy - int(h * 0.18)], fill=(200, 170, 90), width=2)
        draw.line([cx + 6, y0 + 2, cx + 2, cy - int(h * 0.18)], fill=(200, 170, 90), width=2)
        r = max(9, h // 4)
        draw.ellipse([cx - r, cy - int(h * 0.18), cx + r, cy - int(h * 0.18) + 2 * r],
                     fill=(240, 195, 60), outline=(180, 140, 30), width=2)
        draw.text((cx - 4, cy - int(h * 0.18) + r - 6), "N", font=font(B, 12), fill=(120, 85, 10))
        draw.line([x0 + int(w * 0.04), ground, x1 - int(w * 0.04), ground],
                  fill=(170, 130, 80), width=2)
        for i in range(6):
            chx = x0 + int(w * (0.08 + 0.13 * i))
            if i == 4:
                draw.polygon([(chx, ground), (chx + 12, ground - 4), (chx + 14, ground + 2),
                              (chx + 2, ground + 4)], fill=(150, 118, 80))
            else:
                draw.rounded_rectangle([chx, ground - int(h * 0.18), chx + 11, ground],
                                       radius=3, fill=(150, 118, 80))
    elif kind == "gavel":  # courthouse columns and a pair of scales
        draw.polygon([(x0 + int(w * 0.06), y0 + int(h * 0.2)), (x0 + int(w * 0.34),
                       y0 + int(h * 0.04)), (x0 + int(w * 0.62), y0 + int(h * 0.2))],
                     fill=(205, 208, 216))
        for i in range(4):
            cxx = x0 + int(w * (0.1 + 0.12 * i))
            draw.rectangle([cxx, y0 + int(h * 0.22), cxx + 4, ground - 6], fill=(205, 208, 216))
        draw.rectangle([x0 + int(w * 0.06), ground - 6, x0 + int(w * 0.62), ground - 2],
                       fill=(170, 176, 188))
        sx = cx + int(w * 0.24)
        draw.line([sx, y0 + int(h * 0.18), sx, ground - 4], fill=(220, 190, 110), width=2)
        draw.line([sx - int(w * 0.11), y0 + int(h * 0.24), sx + int(w * 0.11),
                   y0 + int(h * 0.3)], fill=(220, 190, 110), width=2)
        for sgn in (-1, 1):
            px = sx + sgn * int(w * 0.11)
            py = y0 + int(h * (0.24 if sgn < 0 else 0.3))
            draw.line([px, py, px - 7, ground - int(h * 0.3)], fill=(220, 190, 110), width=1)
            draw.line([px, py, px + 7, ground - int(h * 0.3)], fill=(220, 190, 110), width=1)
            draw.arc([px - 9, ground - int(h * 0.34), px + 9, ground - int(h * 0.22)], 0, 180,
                     fill=(220, 190, 110), width=2)
    elif kind == "jet":  # a bomber silhouette, a scrambling fighter, radar arcs
        draw.polygon([(cx + int(w * 0.05), y0 + int(h * 0.12)), (x1 - int(w * 0.04),
                       y0 + int(h * 0.2)), (x1 - int(w * 0.12), y0 + int(h * 0.3)),
                       (cx + int(w * 0.12), y0 + int(h * 0.26))], fill=(58, 68, 92))
        nose = (x1 - int(w * 0.34), cy + int(h * 0.02))
        tail = (x0 + int(w * 0.1), cy + int(h * 0.16))
        draw.polygon([(tail[0], tail[1] - 3), (cx - int(w * 0.05), cy - int(h * 0.12)),
                      (nose[0], nose[1] - 2), (nose[0] - int(w * 0.04), nose[1] + 4),
                      (tail[0] + int(w * 0.06), tail[1] + 3)], fill=(208, 218, 230))
        draw.polygon([(cx - int(w * 0.02), cy + int(h * 0.02)), (cx - int(w * 0.2),
                       cy + int(h * 0.26)), (cx + int(w * 0.08), cy + int(h * 0.1))],
                     fill=(150, 165, 185))
        draw.polygon([(tail[0] + 2, tail[1] - 3), (tail[0] - int(w * 0.03),
                       tail[1] - int(h * 0.14)), (tail[0] + int(w * 0.05), tail[1] + 1)],
                     fill=(150, 165, 185))
        draw.ellipse([nose[0] - int(w * 0.09), nose[1] - 4, nose[0] - int(w * 0.03),
                      nose[1] + 1], fill=(90, 160, 210))
        draw.line([tail[0] - int(w * 0.05), tail[1] + 1, tail[0] - 2, tail[1]],
                  fill=(240, 120, 60), width=3)
        for r in (10, 18, 26):
            draw.arc([x1 - int(w * 0.1) - r, y1 - 4 - r, x1 - int(w * 0.1) + r, y1 - 4 + r],
                     200, 320, fill=(110, 220, 160), width=2)
    elif kind == "flags":  # two red flags, two leaders shaking hands
        for fx in (cx - int(w * 0.22), cx + int(w * 0.22)):
            draw.line([fx, y0 + 4, fx, ground], fill=INK, width=2)
            draw.rectangle([fx, y0 + 4, fx + int(w * 0.13), y0 + 4 + int(h * 0.26)],
                           fill=(205, 45, 50))
            draw.ellipse([fx + 3, y0 + 7, fx + 7, y0 + 11], fill=(250, 205, 60))
        draw.line([x0 + int(w * 0.2), ground, x1 - int(w * 0.2), ground], fill=(120, 90, 60), width=3)
        figure(draw, cx - int(w * 0.05), ground, max(1.2, h / 34), (235, 238, 245))
        figure(draw, cx + int(w * 0.05), ground, max(1.2, h / 34), (235, 238, 245))
        draw.line([cx - int(w * 0.03), ground - int(h * 0.3), cx + int(w * 0.03),
                   ground - int(h * 0.3)], fill=(235, 238, 245), width=2)
    elif kind == "parliament":  # a dome, a colonnade, an arc of seats
        draw.rectangle([x0 + int(w * 0.18), ground - int(h * 0.34), x1 - int(w * 0.18),
                        ground], fill=(206, 196, 178))
        for i in range(7):
            cxx = x0 + int(w * (0.21 + 0.095 * i))
            draw.rectangle([cxx, ground - int(h * 0.3), cxx + 3, ground - 2], fill=(120, 110, 95))
        draw.pieslice([cx - int(w * 0.11), ground - int(h * 0.86), cx + int(w * 0.11),
                       ground - int(h * 0.2)], 180, 360, fill=(216, 206, 188))
        draw.line([cx, ground - int(h * 0.86), cx, ground - int(h * 0.98)], fill=INK, width=1)
        draw.rectangle([cx, ground - int(h * 0.98), cx + int(w * 0.05),
                        ground - int(h * 0.9)], fill=(230, 130, 50))
        for rr, cnt in ((0.3, 7), (0.4, 9), (0.5, 11)):
            for i in range(cnt):
                a = math.pi * (i / (cnt - 1)) if cnt > 1 else 0
                px = cx + int(w * rr * math.cos(a)) // 1
                py = ground + 2 + int(h * 0.16 * math.sin(a)) - int(h * 0.14)
                draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(240, 200, 110))


def region_tag(draw, x, y, code):
    label, col = REGIONS[code]
    draw.rectangle([x, y, x + 30, y + 15], fill=col)
    draw.text((x + 4, y + 2), code, font=font(B, 10), fill=(8, 12, 20))
    return label


def card_big(draw, box, story):
    """Top-three card: scene on top, then words, why-line, badge."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL, outline=LINE, width=1)
    scene(draw, story["scene"], (x0 + 4, y0 + 4, x1 - 4, y0 + 80))
    draw.ellipse([x0 + 8, y0 + 8, x0 + 34, y0 + 34], fill=ACCENT)
    draw.text((x0 + 14, y0 + 12), str(story["n"]), font=font(B, 14), fill=(10, 14, 22))
    tag_chip(draw, x1 - 8, y0 + 8, story["tag"])
    region_tag(draw, x0 + 8, y0 + 86, story["region"])
    draw.text((x0 + 44, y0 + 88), story["src"], font=font(R, 10), fill=MUTED)
    badge_chip(draw, x1 - 8, y0 + 87, story["badge"])
    y = text_block(draw, (x0 + 8, y0 + 104), story["head"], font(B, 13), INK,
                   x1 - x0 - 16, 3, 2)
    y = text_block(draw, (x0 + 8, y + 2), story["body"], font(R, 10),
                   (205, 214, 228), x1 - x0 - 16, 2, 3)
    text_block(draw, (x0 + 8, y + 3), "WHY IT MATTERS: " + story["why"],
               font(B, 9), ACCENT, x1 - x0 - 16, 2, 2)


def card_small(draw, box, story):
    """Smaller scene card for stories 4-13."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL, outline=LINE, width=1)
    scene(draw, story["scene"], (x0 + 4, y0 + 4, x1 - 4, y0 + 46))
    draw.ellipse([x0 + 7, y0 + 7, x0 + 25, y0 + 25], fill=ACCENT)
    draw.text((x0 + 11, y0 + 10), str(story["n"]), font=font(B, 11), fill=(10, 14, 22))
    tag_chip(draw, x1 - 7, y0 + 7, story["tag"])
    region_tag(draw, x0 + 7, y0 + 50, story["region"])
    draw.text((x0 + 41, y0 + 52), story["src"], font=font(R, 8), fill=MUTED)
    badge_chip(draw, x1 - 7, y0 + 51, story["badge"])
    y = text_block(draw, (x0 + 7, y0 + 68), story["head"], font(B, 11), INK,
                   x1 - x0 - 14, 2, 2)
    text_block(draw, (x0 + 7, y + 2), story["body"], font(R, 9),
               (205, 214, 228), x1 - x0 - 14, 2, 3)


# ------------------------------------------------------------------ maps
# story locations as (lon, lat); every numbered story gets a pin
LONLAT = {
    1: (31, 50), 2: (56, 26), 3: (-77, 39), 4: (35, 31),
    5: (-150, 0), 6: (84, 28), 7: (2, 48), 8: (-77, 39),
    9: (10, 60), 10: (-77, 39), 11: (127, 31), 12: (116, 40),
    13: (78, 21), 14: (102, 4), 15: (43, 5), 16: (-17, 21),
    17: (25, -22), 18: (31, 46), 19: (48, 29), 20: (53, 32),
    21: (54, 24), 22: (19, 52), 23: (12, 42), 24: (-100, 38),
    25: (33, 15), 26: (-58, -25), 27: (-79, 22), 28: (-70, -30),
    29: (18, -34), 30: (21, 44), 31: (-80, 26), 32: (7, 51),
    33: (0, 51), 34: (-83, 42), 35: (32, 1), 36: (105, 35),
}

# the European stories are numbered in the enlarged inset instead;
# on the main map they stay as plain dots so nothing is lost
INSET_SET = {1, 7, 9, 18, 22, 23, 30, 32, 33}


def draw_land(draw, proj):
    """Draw every coastline ring in order (holes in ocean colour)."""
    for pts, is_hole in LAND_RINGS:
        xy = [proj(lon, lat) for lon, lat in pts]
        if len(xy) >= 3:
            draw.polygon(xy, fill=OCEAN if is_hole else LAND,
                         outline=None if is_hole else LAND_EDGE)


def place_labels(draw, dots, box, lab_font, box_h=15):
    """Greedy non-overlapping number discs around each dot.

    dots: {n: (px, py)}.  Each label is a dark disc with a white
    number; candidates are tried on expanding rings around the dot
    and a leader line is drawn when the disc had to move.
    """
    x0, y0, x1, y1 = box
    placed = []
    for n, (px, py) in sorted(dots.items()):
        t = str(n)
        tw = draw.textlength(t, font=lab_font) + 7
        offsets = []
        for dx in (0, 11, -11, 19, -19, 28, -28, 38, -38, 48, -48):
            for dy in (0, -13, 13, -22, 22, -31, 31):
                if dx == 0 and dy == 0:
                    continue
                offsets.append((dx * dx + dy * dy, dx, dy))
        chosen = None
        for _, dx, dy in sorted(offsets):
            rect = (px + dx - tw / 2, py + dy - box_h / 2,
                    px + dx + tw / 2, py + dy + box_h / 2)
            if rect[0] < x0 + 2 or rect[2] > x1 - 2 or rect[1] < y0 + 2 or rect[3] > y1 - 2:
                continue
            if any(not (rect[2] < a[0] or rect[0] > a[2] or rect[3] < a[1] or rect[1] > a[3])
                   for a in placed):
                continue
            chosen = rect
            break
        if chosen is None:
            chosen = (px - tw / 2, max(y0 + 2, py - 24), px + tw / 2, max(y0 + 2 + box_h, py - 9))
        placed.append(chosen)
        lx, ly = (chosen[0] + chosen[2]) / 2, (chosen[1] + chosen[3]) / 2
        if abs(lx - px) > 7 or abs(ly - py) > 7:
            draw.line([px, py, lx, ly], fill=ACCENT, width=1)
        draw.ellipse([chosen[0], chosen[1], chosen[2], chosen[3]], fill=(10, 16, 26), outline=ACCENT)
        draw.text((chosen[0] + 3.5, chosen[1] + 2), t, font=lab_font, fill=(255, 255, 255))


def world_map(draw, box):
    """The main map: real coastlines, pins for all 36 stories."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=OCEAN, outline=LINE)
    draw.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED - pins by story number (Europe enlarged, right)",
              font=font(B, 10), fill=MUTED)
    ix0, iy0, ix1, iy1 = x0 + 4, y0 + 20, x1 - 4, y1 - 4
    lat_top, lat_bot = 84, -62
    scale = min((ix1 - ix0) / 360.0, (iy1 - iy0) / (lat_top - lat_bot))
    ox = ix0 + ((ix1 - ix0) - 360 * scale) / 2
    oy = iy0 + ((iy1 - iy0) - (lat_top - lat_bot) * scale) / 2

    def proj(lon, lat):
        return (ox + (lon + 180) * scale, oy + (lat_top - lat) * scale)

    draw_land(draw, proj)
    dots = {}
    for n, (lon, lat) in sorted(LONLAT.items()):
        px, py = proj(lon, lat)
        dots[n] = (px, py)
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=ACCENT, outline=(10, 14, 22))
    numbered = {n: p for n, p in dots.items() if n not in INSET_SET}
    place_labels(draw, numbered, (ix0, iy0, ix1, iy1), font(B, 11))


def europe_inset(img, box):
    """Enlarged Europe, newspaper style: the European stories are
    numbered here, where there is room to read them.

    Drawn on its own layer and pasted in, because the coastline
    polygons project far outside the inset window and must be
    clipped to the panel.  The window is tighter than a full
    continent view so the nine stories stay readable at this size.
    """
    x0, y0, x1, y1 = box
    layer = Image.new("RGB", (x1 - x0, y1 - y0), OCEAN)
    draw = ImageDraw.Draw(layer)
    draw.text((6, 4), "EUROPE - ENLARGED", font=font(B, 10), fill=MUTED)
    ix0, iy0, ix1, iy1 = 4, 20, (x1 - x0) - 4, (y1 - y0) - 4
    lon_l, lon_r, lat_top, lat_bot = -11, 33, 67, 35
    scale = min((ix1 - ix0) / (lon_r - lon_l), (iy1 - iy0) / (lat_top - lat_bot))
    ox = ix0 + ((ix1 - ix0) - (lon_r - lon_l) * scale) / 2
    oy = iy0 + ((iy1 - iy0) - (lat_top - lat_bot) * scale) / 2

    def proj(lon, lat):
        return (ox + (lon - lon_l) * scale, oy + (lat_top - lat) * scale)

    draw_land(draw, proj)
    # repaint everything outside the map window (the polygons bleed)
    draw.rectangle([0, 0, x1 - x0, iy0], fill=OCEAN)
    draw.rectangle([0, 0, ix0, y1 - y0], fill=OCEAN)
    draw.rectangle([ix1, 0, x1 - x0, y1 - y0], fill=OCEAN)
    draw.rectangle([0, iy1, x1 - x0, y1 - y0], fill=OCEAN)
    draw.text((6, 4), "EUROPE - ENLARGED", font=font(B, 10), fill=MUTED)
    dots = {}
    for n in sorted(INSET_SET):
        px, py = proj(*LONLAT[n])
        dots[n] = (px, py)
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=ACCENT, outline=(10, 14, 22))
    place_labels(draw, dots, (ix0, iy0, ix1, iy1), font(B, 11))
    draw.rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], outline=LINE)
    img.paste(layer, (x0, y0))


def build(path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # header
    d.rectangle([0, 0, W, 54], fill=(6, 14, 28))
    d.text((16, 7), "WORLD NEWS IN ONE IMAGE", font=font(B, 26), fill=INK)
    d.text((16, 37), "Thursday 3 December 2026  -  36 stories  -  7 regions  -  every story sourced",
           font=font(R, 12), fill=MUTED)
    d.rectangle([838, 7, 1008, 48], fill=ACCENT)
    d.text((856, 11), "3 DEC 2026", font=font(B, 18), fill=(10, 14, 22))
    d.text((856, 32), "THURSDAY", font=font(B, 10), fill=(10, 14, 22))

    # numbers strip
    y = 60
    nw = (W - 32 - 6 * 6) // 7
    for i, (num, label) in enumerate(NUMBER_STRIP):
        x = 16 + i * (nw + 6)
        d.rectangle([x, y, x + nw, y + 44], fill=PANEL2, outline=LINE)
        d.text((x + 8, y + 3), num, font=font(B, 18), fill=ACCENT)
        ly = y + 25
        for ln in label.split("\n"):
            d.text((x + 8, ly), ln, font=font(R, 8), fill=MUTED)
            ly += 10

    # region band + timeline
    y = 112
    counts = {}
    for s in TOP + MID:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    for _, reg, *_ in LIST:
        counts[reg] = counts.get(reg, 0) + 1
    x = 16
    d.text((x, y), "REGIONS:", font=font(B, 11), fill=MUTED)
    x += 74
    for code, (label, col) in REGIONS.items():
        tw = int(d.textlength(f"{label} {counts.get(code, 0)}", font=font(B, 10))) + 16
        d.rectangle([x, y - 2, x + tw, y + 15], fill=col)
        d.text((x + 8, y), f"{label} {counts.get(code, 0)}", font=font(B, 10), fill=(8, 12, 20))
        x += tw + 6
    tl = "  ".join(f"{t} UTC  {label}" for t, label in TIMELINE)
    d.text((16, y + 21), "REPORTED:  " + tl, font=font(R, 9), fill=MUTED)

    # top three cards: scene on top, words below
    y = 152
    cw = (W - 32 - 16) // 3
    for i, s in enumerate(TOP):
        x = 16 + i * (cw + 8)
        card_big(d, (x, y, x + cw, y + 200), s)

    # ten smaller scene cards, five across and two rows
    y = 360
    cw5 = (W - 32 - 4 * 8) // 5
    for i, s in enumerate(MID):
        x = 16 + (i % 5) * (cw5 + 8)
        yy = y + (i // 5) * 144
        card_small(d, (x, yy, x + cw5, yy + 136), s)

    # numbered text list for stories 14-36, two columns of twelve
    y = 656
    d.text((16, y), "ALSO ON 3 DECEMBER - STORIES 14-36 IN BRIEF", font=font(B, 11), fill=MUTED)
    legend = "BADGES: CONFIRMED = 2+ OUTLETS - OFFICIAL = THE BODY ITSELF - REPORTED = SINGLE OUTLET"
    d.text((W - 16 - int(d.textlength(legend, font=font(B, 8))), y + 2), legend,
           font=font(B, 8), fill=MUTED)
    d.line([16, y + 18, W - 16, y + 18], fill=LINE, width=1)
    colw = (W - 32 - 12) // 2
    for idx, (n, reg, head, detail, src) in enumerate(LIST):
        cx = 16 + (idx // 12) * (colw + 12)
        cy = y + 24 + (idx % 12) * 11
        d.ellipse([cx, cy, cx + 12, cy + 12], fill=REGIONS[reg][1])
        d.text((cx + 2, cy + 2), str(n), font=font(B, 8), fill=(8, 12, 20))
        line = f"{head} - {detail} ({src})"
        d.text((cx + 16, cy + 1), line, font=font(R, 8), fill=(215, 222, 235))

    # bottom row: main map (left), Europe inset + excluded box (right)
    y = 816
    world_map(d, (16, y, 688, 1004))
    europe_inset(img, (696, y, W - 16, 926))
    bx, by = 696, 934
    d.rectangle([bx, by, W - 16, 1004], fill=PANEL, outline=LINE)
    d.text((bx + 10, by + 5), "CHECKED AND EXCLUDED - NOT 3 DEC NEWS:", font=font(B, 10), fill=ACCENT)
    ey = by + 21
    for item in EXCLUDED:
        d.text((bx + 10, ey), "x  " + item, font=font(R, 9), fill=MUTED)
        ey += 10

    d.text((16, 1009), "Sources: Reuters, AP, BBC, AFP, CNBC, WMO and wire reports of 3 Dec 2026.",
           font=font(R, 8), fill=MUTED)
    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    build("entry.png")
