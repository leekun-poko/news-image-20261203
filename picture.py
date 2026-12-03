"""Draw the one-image summary of Thursday 3 December 2026 world news.

Layout (1024 x 1024), modelled on the winning entries of this daily
series: a numbers strip under the header, region colour bands, three
big scene cards, nine smaller scene cards, a numbered text list that
brings the total to 36 stories across 7 regions, a UTC timeline of
reported-at times, and a box that names the stories checked and
excluded as not-3-December news.

Map v3 (after two rounds of review): the map panel is a wide band
across the bottom left, the coastlines come from real Natural Earth
50m land polygons (see land_data.py) instead of hand-drawn shapes,
pins are bigger with dark discs and white numbers, and Europe - the
densest cluster - gets its own enlarged inset panel, newspaper
style, where the European stories carry their numbers.  On the main
map those stories are plain dots.
"""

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


# ---------------------------------------------------------------- scenes
def scene(draw, kind, box):
    """A small drawn scene (not an icon) inside box = (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    sky = {
        "kyiv": (52, 62, 92), "tanker": (30, 70, 105), "chip": (40, 48, 88),
        "ballot": (70, 80, 110), "thermo": (95, 55, 45), "flood": (35, 80, 95),
        "shield": (45, 70, 110), "folder": (80, 70, 55), "medal": (85, 75, 40),
        "gavel": (75, 60, 45), "jet": (40, 75, 115), "flags": (90, 50, 50),
    }.get(kind, (50, 60, 85))
    draw.rectangle(box, fill=sky)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    w, h = x1 - x0, y1 - y0
    if kind == "kyiv":  # buildings, a hit roof, smoke and flame
        for i, bh in enumerate((0.55, 0.8, 0.65)):
            bx = x0 + 12 + i * (w // 3)
            draw.rectangle([bx, y1 - int(h * bh), bx + w // 4, y1 - 6], fill=(25, 30, 45))
            for wy in range(y1 - int(h * bh) + 8, y1 - 14, 12):
                draw.rectangle([bx + 5, wy, bx + 10, wy + 5], fill=(240, 200, 90))
        draw.polygon([(cx - 8, y0 + 16), (cx + 16, y0 + 26), (cx - 2, y0 + 34)], fill=(235, 90, 40))
        for r in (16, 24, 33):
            draw.ellipse([cx + 6 - r // 2, y0 + 4, cx + 6 + r // 2, y0 + 4 + r // 2], fill=(90, 95, 110))
    elif kind == "tanker":  # sea, hull, fire on deck
        draw.rectangle([x0, y1 - h // 3, x1, y1], fill=(20, 55, 90))
        draw.polygon([(x0 + 18, y1 - h // 3), (x1 - 18, y1 - h // 3),
                      (x1 - 34, y1 - 10), (x0 + 34, y1 - 10)], fill=(30, 32, 40))
        draw.rectangle([cx - 26, y1 - h // 3 - 14, cx + 26, y1 - h // 3], fill=(120, 60, 45))
        draw.polygon([(cx - 6, y0 + 12), (cx + 10, y0 + 30), (cx - 12, y0 + 32)], fill=(240, 110, 35))
        draw.ellipse([cx + 2, y0 + 4, cx + 22, y0 + 20], fill=(95, 100, 115))
    elif kind == "chip":  # microchip in front of a domed capitol
        draw.rectangle([x0 + 14, y1 - 26, x1 - 14, y1 - 8], fill=(28, 34, 55))
        draw.pieslice([cx - 30, y1 - 58, cx + 30, y1 + 2], 180, 360, fill=(200, 205, 215))
        draw.rectangle([cx - 20, cy - 6, cx + 20, cy + 26], outline=(90, 230, 200), width=3)
        draw.rectangle([cx - 9, cy + 4, cx + 9, cy + 18], fill=(90, 230, 200))
        for d in (-26, 26):
            draw.line([cx + d, cy + 2, cx + d, cy + 20], fill=(90, 230, 200), width=2)
    elif kind == "ballot":
        draw.rectangle([cx - 26, cy - 16, cx + 26, cy + 20], outline=INK, width=2)
        draw.line([cx - 26, cy - 16, cx, cy + 2], fill=INK, width=2)
        draw.line([cx + 26, cy - 16, cx, cy + 2], fill=INK, width=2)
        draw.line([cx - 12, cy + 6, cx - 3, cy + 14], fill=(90, 220, 120), width=3)
        draw.line([cx - 3, cy + 14, cx + 14, cy - 4], fill=(90, 220, 120), width=3)
    elif kind == "thermo":
        draw.ellipse([cx - 10, cy + 6, cx + 10, cy + 26], fill=(235, 80, 50))
        draw.rectangle([cx - 4, cy - 24, cx + 4, cy + 12], fill=(235, 80, 50))
        draw.arc([x0 + 16, y0 + 10, x1 - 16, y1 - 4], 200, 330, fill=(250, 180, 60), width=3)
        draw.line([x0 + 18, cy + 18, x1 - 18, cy + 18], fill=(70, 150, 220), width=3)
    elif kind == "flood":
        draw.rectangle([x0, y1 - h // 2, x1, y1], fill=(35, 110, 150))
        for i in range(3):
            draw.arc([x0 + 10 + i * 30, y1 - 22, x0 + 38 + i * 30, y1 - 8], 0, 180, fill=(170, 220, 245), width=2)
        draw.polygon([(cx - 24, cy + 6), (cx, cy - 16), (cx + 24, cy + 6)], fill=(150, 100, 60))
        draw.rectangle([cx - 16, cy + 6, cx + 16, cy + 18], fill=(110, 75, 45))
    elif kind == "shield":
        draw.polygon([(cx, y0 + 8), (cx + 22, y0 + 16), (cx + 22, cy + 8),
                      (cx, y1 - 8), (cx - 22, cy + 8), (cx - 22, y0 + 16)], outline=(120, 200, 250), width=3)
        draw.polygon([(cx, y0 + 20), (cx + 7, y0 + 30), (cx - 7, y0 + 30)], fill=(250, 210, 70))
        for a in range(0, 360, 45):
            import math
            px = cx + int(11 * math.cos(math.radians(a)))
            py = cy + 12 + int(11 * math.sin(math.radians(a)))
            draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(250, 210, 70))
    elif kind == "folder":
        draw.rectangle([cx - 26, cy - 10, cx + 26, cy + 20], fill=(215, 175, 95))
        draw.rectangle([cx - 26, cy - 18, cx - 4, cy - 10], fill=(215, 175, 95))
        draw.rectangle([cx - 18, cy - 4, cx + 18, cy + 12], fill=(240, 238, 230))
        draw.line([cx - 12, cy + 2, cx + 12, cy + 2], fill=(90, 90, 90), width=2)
        draw.line([cx - 12, cy + 8, cx + 6, cy + 8], fill=(90, 90, 90), width=2)
    elif kind == "medal":
        draw.polygon([(cx - 12, y0 + 6), (cx, y0 + 18), (cx + 12, y0 + 6),
                      (cx + 8, cy + 2), (cx - 8, cy + 2)], fill=(70, 110, 190))
        draw.ellipse([cx - 13, cy - 2, cx + 13, cy + 24], fill=(240, 195, 60), outline=(180, 140, 30), width=2)
        draw.text((cx - 4, cy + 4), "N", font=font(B, 13), fill=(120, 85, 10))
    elif kind == "gavel":
        draw.line([cx - 20, cy - 12, cx + 8, cy + 12], fill=(200, 160, 100), width=5)
        draw.rectangle([cx + 2, cy - 22, cx + 22, cy - 8], fill=(170, 125, 75))
        draw.rectangle([cx - 26, cy + 18, cx + 14, cy + 23], fill=(170, 125, 75))
    elif kind == "jet":
        draw.polygon([(x0 + 16, cy + 8), (cx + 10, cy - 12), (x1 - 14, cy - 2),
                      (cx + 4, cy + 4), (x0 + 30, cy + 16)], fill=(205, 215, 228))
        draw.polygon([(cx - 4, cy + 2), (cx - 20, cy + 18), (cx + 2, cy + 16)], fill=(150, 165, 185))
        draw.line([x0 + 12, y0 + 12, x0 + 44, y0 + 12], fill=(240, 120, 90), width=2)
    elif kind == "flags":
        for i, col in enumerate(((215, 60, 60), (250, 205, 60))):
            fx = cx - 24 + i * 30
            draw.line([fx, y0 + 8, fx, y1 - 8], fill=INK, width=2)
            draw.rectangle([fx, y0 + 8, fx + 24, y0 + 22], fill=col)
        draw.line([cx - 24, y1 - 14, cx + 42, y1 - 14], fill=(120, 90, 60), width=3)


def region_tag(draw, x, y, code):
    label, col = REGIONS[code]
    draw.rectangle([x, y, x + 30, y + 15], fill=col)
    draw.text((x + 4, y + 2), code, font=font(B, 10), fill=(8, 12, 20))
    return label


def card(draw, box, story, big=False):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PANEL, outline=LINE, width=1)
    if not big:
        # compact card: scene panel on the left, words on the right
        scene(draw, story["scene"], (x0 + 4, y0 + 4, x0 + 56, y1 - 4))
        draw.ellipse([x0 + 7, y0 + 7, x0 + 27, y0 + 27], fill=ACCENT)
        draw.text((x0 + 11, y0 + 10), str(story["n"]), font=font(B, 11), fill=(10, 14, 22))
        tx = x0 + 64
        region_tag(draw, tx, y0 + 5, story["region"])
        draw.text((tx + 36, y0 + 6), story["src"], font=font(R, 9), fill=MUTED)
        y = text_block(draw, (tx, y0 + 24), story["head"], font(B, 11), INK, x1 - tx - 6, 2, 2)
        text_block(draw, (tx, y + 2), story["body"], font(R, 9), (205, 214, 228),
                   x1 - tx - 6, 2, 3)
        return
    # big card, horizontal: scene on the left, words on the right, so
    # the card needs less height and the map band below gets more
    scene(draw, story["scene"], (x0 + 4, y0 + 4, x0 + 96, y1 - 4))
    draw.ellipse([x0 + 8, y0 + 8, x0 + 34, y0 + 34], fill=ACCENT)
    draw.text((x0 + 14, y0 + 12), str(story["n"]), font=font(B, 14), fill=(10, 14, 22))
    tx = x0 + 104
    region_tag(draw, tx, y0 + 6, story["region"])
    draw.text((tx + 36, y0 + 7), story["src"], font=font(R, 10), fill=MUTED)
    y = text_block(draw, (tx, y0 + 26), story["head"], font(B, 13), INK, x1 - tx - 8, 3, 2)
    text_block(draw, (tx, y + 3), story["body"], font(R, 10), (205, 214, 228),
               x1 - tx - 8, 2, 4)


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
    clipped to the panel.
    """
    x0, y0, x1, y1 = box
    layer = Image.new("RGB", (x1 - x0, y1 - y0), OCEAN)
    draw = ImageDraw.Draw(layer)
    draw.text((6, 4), "EUROPE - ENLARGED", font=font(B, 10), fill=MUTED)
    ix0, iy0, ix1, iy1 = 4, 20, (x1 - x0) - 4, (y1 - y0) - 4
    lon_l, lon_r, lat_top, lat_bot = -14, 44, 71, 34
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
    tl = "   ".join(f"{t} UTC  {label}" for t, label in TIMELINE)
    d.text((16, y + 21), "REPORTED (UTC):  " + tl, font=font(R, 10), fill=MUTED)

    # top three cards (horizontal layout)
    y = 152
    cw = (W - 32 - 16) // 3
    for i, s in enumerate(TOP):
        x = 16 + i * (cw + 8)
        card(d, (x, y, x + cw, y + 112), s, big=True)

    # middle nine cards
    y = 272
    cw3 = (W - 32 - 16) // 3
    for i, s in enumerate(MID):
        x = 16 + (i % 3) * (cw3 + 8)
        yy = y + (i // 3) * 88
        card(d, (x, yy, x + cw3, yy + 84), s)

    # numbered text list, two columns of twelve
    y = 546
    d.line([16, y - 6, W - 16, y - 6], fill=LINE, width=1)
    colw = (W - 32 - 12) // 2
    for idx, (n, reg, head, detail, src) in enumerate(LIST):
        cx = 16 + (idx // 12) * (colw + 12)
        cy = y + (idx % 12) * 15
        d.ellipse([cx, cy + 1, cx + 14, cy + 15], fill=REGIONS[reg][1])
        d.text((cx + 3, cy + 3), str(n), font=font(B, 8), fill=(8, 12, 20))
        line = f"{head} - {detail} ({src})"
        # shrink the detail, never the headline, if the line is too long
        while d.textlength(line, font=font(R, 9)) > colw - 20 and len(detail) > 10:
            detail = detail[:-8].rsplit(" ", 1)[0]
            line = f"{head} - {detail}... ({src})"
        d.text((cx + 18, cy + 2), line, font=font(R, 9), fill=(215, 222, 235))

    # bottom row: main map (left), Europe inset + excluded box (right)
    y = 734
    world_map(d, (16, y, 688, 1000))
    europe_inset(img, (696, y, W - 16, 892))
    bx, by = 696, 900
    d.rectangle([bx, by, W - 16, 1000], fill=PANEL, outline=LINE)
    d.text((bx + 10, by + 5), "CHECKED AND EXCLUDED - NOT 3 DEC NEWS:", font=font(B, 10), fill=ACCENT)
    ey = by + 23
    for item in EXCLUDED:
        d.text((bx + 10, ey), "x  " + item, font=font(R, 9), fill=MUTED)
        ey += 12
    d.text((bx + 10, ey + 3), "Only 3 Dec 2026 events (any time zone) are numbered.", font=font(R, 8), fill=MUTED)

    d.text((16, 1007), "Sources: Reuters, AP, BBC, AFP, CNBC, WMO and wire reports of 3 Dec 2026.",
           font=font(R, 9), fill=MUTED)
    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    build("entry.png")
