#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page, 1024x1024 PNG.

Fresh build for news-image-20261203 r1. All drawing is flat vector
shapes with PIL; all text is set in Liberation fonts shipped in fonts/.
Deterministic: same input data -> same PNG bytes.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data as D

W, H = 1024, 1024
PAPER = (247, 241, 222)
INK = (17, 17, 17)
RED = (176, 30, 30)
NAVY = (31, 58, 95)
TEAL = (14, 107, 107)
GOLD = (150, 105, 10)
GREY = (107, 99, 83)
LIGHT = (232, 224, 205)
GREEN = (28, 110, 45)
AMBER = (166, 110, 0)
REGION_COLORS = {
    "EUROPE": (31, 58, 95),
    "ASIA": (176, 30, 30),
    "MIDDLE EAST": (150, 105, 10),
    "AFRICA": (14, 107, 107),
    "NORTH AMERICA": (90, 60, 120),
    "SOUTH AMERICA": (40, 130, 70),
    "OCEANIA": (200, 90, 40),
    "WORLD": (107, 99, 83),
}
PILL_COLORS = {
    "CONFIRMED": (28, 110, 45),
    "OFFICIAL": (31, 58, 95),
    "REPORTED": (166, 110, 0),
    "CLAIM": (176, 30, 30),
}

BASE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


SERIF = "LiberationSerif-Bold.ttf"
SERIF_R = "LiberationSerif-Regular.ttf"
SANS = "LiberationSans-Regular.ttf"
SANS_B = "LiberationSans-Bold.ttf"
SANS_I = "LiberationSans-Italic.ttf"


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def pill(draw, x, y, label):
    f = font(SANS_B, 9)
    w = draw.textlength(label, font=f) + 10
    draw.rounded_rectangle([x, y, x + w, y + 13], radius=6,
                           fill=PILL_COLORS[label])
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 196, 160))
    d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.45)], fill=(135, 165, 200))
    # skyline
    base = y0 + h
    for i, (bx, bw, bh) in enumerate([(0, 26, 46), (30, 20, 62), (54, 30, 52),
                                      (88, 22, 70), (114, 28, 58), (146, 24, 66),
                                      (174, 30, 48), (208, 22, 60), (234, 26, 52),
                                      (264, 24, 64), (292, 26, 50)]):
        if bx + bw > w:
            break
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(38, 52, 84))
        for wy in range(base - bh + 6, base - 4, 10):
            for wx in range(x0 + bx + 4, x0 + bx + bw - 3, 8):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(250, 200, 80))
    # drone + blast
    d.ellipse([x0 + w - 52, y0 + 8, x0 + w - 40, y0 + 20], fill=(60, 60, 60))
    d.ellipse([x0 + w - 84, y0 + 26, x0 + w - 66, y0 + 44], fill=(230, 120, 40))
    d.ellipse([x0 + w - 78, y0 + 30, x0 + w - 72, y0 + 36], fill=(255, 220, 90))


def scene_boat(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + int(h * 0.55)], fill=(150, 190, 220))
    d.ellipse([x0 + w - 46, y0 + 6, x0 + w - 18, y0 + 34], fill=(255, 205, 80))
    d.rectangle([x0, y0 + int(h * 0.55), x0 + w, y0 + h], fill=(28, 90, 140))
    # waves
    for yy in (int(h * 0.62), int(h * 0.78), int(h * 0.92)):
        for xx in range(0, w, 26):
            d.arc([x0 + xx, y0 + yy, x0 + xx + 24, y0 + yy + 12],
                  180, 360, fill=(255, 255, 255), width=2)
    # hull + mast
    d.polygon([(x0 + 60, y0 + h - 26), (x0 + w - 60, y0 + h - 26),
               (x0 + w - 84, y0 + h - 8), (x0 + 84, y0 + h - 8)],
              fill=(150, 40, 30))
    d.rectangle([x0 + w // 2 - 2, y0 + 18, x0 + w // 2 + 2, y0 + h - 26],
                fill=(90, 60, 30))
    d.polygon([(x0 + w // 2 + 2, y0 + 20), (x0 + w // 2 + 44, y0 + 44),
               (x0 + w // 2 + 2, y0 + 44)], fill=(240, 240, 230))


def scene_beijing(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(190, 210, 225))
    # gate: red walls, tiered roofs
    d.rectangle([x0 + 70, y0 + 34, x0 + w - 70, y0 + h - 8], fill=(176, 30, 30))
    d.polygon([(x0 + 52, y0 + 36), (x0 + w - 52, y0 + 36),
               (x0 + w - 70, y0 + 22), (x0 + 70, y0 + 22)], fill=(40, 70, 110))
    d.polygon([(x0 + 86, y0 + 20), (x0 + w - 86, y0 + 20),
               (x0 + w - 100, y0 + 8), (x0 + 100, y0 + 8)], fill=(40, 70, 110))
    d.rectangle([x0 + w // 2 - 16, y0 + 52, x0 + w // 2 + 16, y0 + h - 8],
                fill=(120, 20, 20))
    # flags
    for fx, col in ((x0 + 18, (222, 40, 40)), (x0 + w - 30, (40, 70, 160))):
        d.rectangle([fx, y0 + 8, fx + 2, y0 + 44], fill=(60, 60, 60))
        d.polygon([(fx + 2, y0 + 8), (fx + 24, y0 + 14), (fx + 2, y0 + 20)],
                  fill=col)


def scene_parliament(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(222, 214, 190))
    cx = x0 + w // 2
    d.rectangle([x0 + 14, y0 + h - 22, x0 + w - 14, y0 + h - 8], fill=(90, 80, 60))
    for i in range(5):
        bx = x0 + 26 + i * 34
        d.rectangle([bx, y0 + 30, bx + 10, y0 + h - 22], fill=(240, 235, 220))
    d.rectangle([x0 + 20, y0 + 26, x0 + w - 20, y0 + 34], fill=(240, 235, 220))
    d.pieslice([cx - 34, y0 + 2, cx + 34, y0 + 44], 180, 360, fill=(150, 105, 10))
    d.rectangle([cx - 2, y0 - 2, cx + 2, y0 + 6], fill=(150, 105, 10))


def scene_scales(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(225, 220, 205))
    cx, top = x0 + w // 2, y0 + 8
    d.rectangle([cx - 2, top, cx + 2, y0 + h - 12], fill=(60, 60, 60))
    d.polygon([(cx - 52, top + 16), (cx + 52, top + 16), (cx, top + 2)],
              fill=(60, 60, 60))
    for s in (-1, 1):
        px = cx + s * 46
        d.line([px, top + 16, px, top + 30], fill=(60, 60, 60), width=2)
        d.pieslice([px - 20, top + 28, px + 20, top + 46], 0, 180,
                   fill=(176, 30, 30) if s < 0 else (31, 58, 95))
    d.ellipse([cx - 4, top - 2, cx + 4, top + 6], fill=(176, 30, 30))
    d.rectangle([cx - 22, y0 + h - 12, cx + 22, y0 + h - 6], fill=(60, 60, 60))


def scene_capitol(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(210, 220, 230))
    cx = x0 + w // 2
    d.rectangle([x0 + 12, y0 + h - 20, x0 + w - 12, y0 + h - 8], fill=(240, 240, 235))
    for i in range(4):
        bx = x0 + 30 + i * 40
        d.rectangle([bx, y0 + 36, bx + 12, y0 + h - 20], fill=(250, 250, 245))
    d.rectangle([x0 + 22, y0 + 32, x0 + w - 22, y0 + 40], fill=(250, 250, 245))
    d.pieslice([cx - 30, y0 + 6, cx + 30, y0 + 46], 180, 360, fill=(31, 58, 95))
    d.rectangle([cx - 2, y0, cx + 2, y0 + 8], fill=(31, 58, 95))


def scene_tents(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(150, 170, 195))
    for i in range(3):
        d.line([(x0 + 10 + i * 8, y0 + 6), (x0 + 26 + i * 8, y0 + 22)],
               fill=(200, 210, 225), width=2)
    # ground + tents
    d.rectangle([x0, y0 + int(h * 0.55), x0 + w, y0 + h], fill=(120, 95, 65))
    for i, tx in enumerate((16, 78, 140)):
        col = (235, 225, 200) if i != 1 else (200, 190, 160)
        d.polygon([(x0 + tx, y0 + h - 30), (x0 + tx + 26, y0 + h - 52),
                   (x0 + tx + 52, y0 + h - 30)], fill=col)
        d.rectangle([x0 + tx + 20, y0 + h - 30, x0 + tx + 32, y0 + h - 14],
                    fill=(90, 70, 45))
    # rain
    for i in range(6):
        rx = x0 + 8 + i * 30
        d.line([(rx, y0 + 26), (rx - 6, y0 + 44)], fill=(230, 235, 245), width=2)


def scene_orbit(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(18, 28, 55))
    for sx, sy in ((30, 14), (90, 8), (150, 20), (180, 10), (60, 30)):
        d.ellipse([x0 + sx, y0 + sy, x0 + sx + 3, y0 + sy + 3], fill=(255, 255, 255))
    d.ellipse([x0 - 30, y0 + h - 40, x0 + 70, y0 + h + 30], fill=(90, 130, 180))
    d.ellipse([x0 + 8, y0 + h - 18, x0 + 40, y0 + h + 4], fill=(140, 180, 210))
    # satellite
    cx, cy = x0 + w - 70, y0 + 26
    d.rectangle([cx - 8, cy - 6, cx + 8, cy + 6], fill=(220, 220, 210))
    d.rectangle([cx - 34, cy - 4, cx - 10, cy + 4], fill=(40, 90, 160))
    d.rectangle([cx + 10, cy - 4, cx + 34, cy + 4], fill=(40, 90, 160))
    d.line([cx - 30, cy + 22, cx + 30, cy - 14], fill=(255, 200, 80), width=2)


def scene_building(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(205, 200, 185))
    d.rectangle([x0 + 40, y0 + 10, x0 + w - 40, y0 + h - 8], fill=(120, 100, 70))
    for r in range(3):
        for c in range(5):
            d.rectangle([x0 + 52 + c * 22, y0 + 20 + r * 20,
                         x0 + 64 + c * 22, y0 + 32 + r * 20],
                        fill=(250, 210, 90))
    d.rectangle([x0 + 30, y0 + h - 8, x0 + w - 30, y0 + h - 2], fill=(90, 80, 60))


def scene_quake(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(245, 240, 225))
    mid = y0 + h // 2
    pts = []
    x = x0 + 6
    amps = [0, 2, -3, 2, 0, 14, -18, 10, -6, 2, 0, 4, -4, 0]
    for a in amps:
        pts.append((x, mid + a))
        x += (w - 12) // len(amps)
    d.line(pts, fill=(176, 30, 30), width=3)
    d.line([(x0, mid), (x0 + w, mid)], fill=(180, 170, 150), width=1)


def scene_shield(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(210, 220, 235))
    cx = x0 + w // 2
    d.polygon([(cx - 30, y0 + 8), (cx + 30, y0 + 8), (cx + 30, y0 + 38),
               (cx, y0 + h - 8), (cx - 30, y0 + 38)], fill=(31, 58, 95))
    d.ellipse([cx - 8, y0 + 20, cx + 8, y0 + 36], fill=(255, 205, 80))


def scene_chess(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(225, 215, 190))
    n = 4
    cs = min(w, h) // n
    ox = x0 + (w - cs * n) // 2
    oy = y0 + (h - cs * n) // 2
    for r in range(n):
        for c in range(n):
            col = (240, 235, 220) if (r + c) % 2 == 0 else (60, 50, 40)
            d.rectangle([ox + c * cs, oy + r * cs,
                         ox + (c + 1) * cs, oy + (r + 1) * cs], fill=col)
    d.ellipse([ox + 6, oy + 6, ox + cs - 6, oy + cs - 6], fill=(255, 255, 255),
              outline=(40, 40, 40))
    d.ellipse([ox + 2 * cs + 6, oy + 2 * cs + 6, ox + 3 * cs - 6, oy + 3 * cs - 6],
              fill=(30, 30, 30))


SCENES = {
    "kyiv": scene_kyiv, "boat": scene_boat, "beijing": scene_beijing,
    "parliament": scene_parliament, "scales": scene_scales,
    "capitol": scene_capitol, "tents": scene_tents, "orbit": scene_orbit,
    "building": scene_building, "quake": scene_quake, "shield": scene_shield,
    "chess": scene_chess,
}


def draw_scene(img, name, x0, y0, w, h):
    """Paint a flat scene on a 320x64 canvas, then scale it into the box.

    The painters are tuned for a wide flat strip; scaling keeps every
    panel's picture intact whatever box height the layout gives it.
    """
    tmp = Image.new("RGB", (320, 64), PAPER)
    td = ImageDraw.Draw(tmp)
    SCENES[name](td, 0, 0, 320, 64)
    tmp = tmp.resize((max(1, int(w)), max(1, int(h))), Image.LANCZOS)
    img.paste(tmp, (int(x0), int(y0)))


# ---------------------------------------------------------------- map
NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
      (-75, 72), (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35),
      (-80, 25), (-90, 20), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
      (-125, 48), (-140, 60), (-155, 58), (-165, 60)]
SA = [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
      (-48, -28), (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-75, -20),
      (-80, -5), (-80, 5)]
EU = [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
      (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
      (15, 70), (10, 68), (5, 60), (0, 55), (-5, 50), (-10, 45), (-10, 38)]
AF = [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
      (40, 15), (43, 11), (48, 10), (51, 12), (45, 0), (40, -10), (35, -20),
      (32, -28), (25, -34), (18, -35), (15, -25), (12, -15), (9, -5), (9, 4),
      (-8, 5), (-15, 10)]
AS = [(30, 62), (40, 68), (50, 70), (60, 70), (70, 72), (80, 73), (90, 75),
      (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
      (160, 66), (162, 60), (158, 52), (142, 50), (140, 42), (130, 38),
      (127, 35), (122, 30), (115, 22), (108, 18), (105, 10), (100, 8),
      (95, 15), (90, 22), (85, 20), (80, 15), (77, 8), (73, 20), (66, 25),
      (60, 25), (55, 26), (50, 30), (43, 35), (36, 36), (30, 36)]
OC = [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (135, -35),
      (140, -38), (147, -39), (150, -37), (153, -32), (153, -27), (146, -19),
      (142, -11), (136, -12), (132, -12), (130, -13), (126, -14), (122, -17),
      (118, -20)]
CONTINENTS = [NA, SA, EU, AF, AS, OC]


def draw_map(d, x0, y0, w, h, stories):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(205, 225, 235),
                outline=INK, width=1)
    # graticule
    for gx in range(1, 6):
        d.line([(x0 + w * gx / 6, y0), (x0 + w * gx / 6, y0 + h)],
               fill=(185, 205, 218), width=1)
    for gy in range(1, 4):
        d.line([(x0, y0 + h * gy / 4), (x0 + w, y0 + h * gy / 4)],
               fill=(185, 205, 218), width=1)
    # continents (equirectangular over -170..190 lon, -58..84 lat)
    def proj(lon, lat):
        px = x0 + (lon + 170) / 360.0 * w
        py = y0 + (84 - lat) / 142.0 * h
        return (px, py)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(210, 195, 150),
                  outline=(150, 135, 100))
    # pins
    f = font(SANS_B, 9)
    for (n, _r, _b, _h, _dk, _p, _s, _sc, lon, lat) in stories:
        if lon is None:
            continue
        px, py = proj(lon, lat)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                  outline=(255, 255, 255), width=1)
        tw = d.textlength(str(n), font=f)
        d.text((px - tw / 2, py - 5), str(n), font=f, fill=(255, 255, 255))
    # orbit pin (story 8): satellite glyph, top-right of the map
    px, py = x0 + w - 26, y0 + 16
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=NAVY,
              outline=(255, 255, 255), width=1)
    d.text((px - 3, py - 5), "8", font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def render(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 14  # margin
    # top rule
    d.rectangle([0, 0, W, 5], fill=INK)
    # masthead
    text(d, (M, 10), "THE WORLD IN ONE PAGE", font(SERIF, 42))
    text(d, (W - M, 22), "No. 337  ·  2026", font(SANS, 11), fill=GREY,
         anchor="ra")
    # date bar
    d.rectangle([M, 58, W - M, 86], fill=RED)
    text(d, (W // 2, 64), "THURSDAY 3 DECEMBER 2026", font(SERIF, 22),
         fill=(255, 255, 255), anchor="ma")
    # kicker
    text(d, (M, 90), "35 STORIES  ·  8 REGIONS  ·  ONE DAY",
         font(SANS_B, 11))
    text(d, (W - M, 90), "THE DAY'S WORLD NEWS ON ONE PAGE",
         font(SANS, 11), fill=GREY, anchor="ra")

    # ---- THE DAY IN UTC strip
    y = 108
    d.rectangle([M, y, W - M, y + 30], fill=NAVY)
    text(d, (M + 8, y + 8), "THE DAY IN UTC", font(SANS_B, 11),
         fill=(255, 210, 90))
    cw = (W - 2 * M - 130) / 7.0
    for i, (t, ev) in enumerate(D.UTC_STRIP):
        cx = M + 130 + i * cw
        text(d, (cx, y + 3), t, font(SANS_B, 11), fill=(255, 210, 90))
        for j, ln in enumerate(wrap(d, ev, font(SANS, 8), cw - 8)):
            text(d, (cx, y + 15 + j * 9), ln, font(SANS, 8),
                 fill=(255, 255, 255))

    # ---- trio
    y = 144
    tw = int((W - 2 * M - 12) / 3.0)
    th = 196
    for i, st in enumerate(D.TRIO):
        n, reg, beat, head, deck, p, src, scene, lon, lat = st
        x0 = int(M + i * (tw + 6))
        d.rectangle([x0, y, x0 + tw, y + th], outline=INK, width=1,
                    fill=(255, 255, 255))
        # badge + kicker
        d.ellipse([x0 + 6, y + 6, x0 + 24, y + 24], fill=RED)
        f = font(SANS_B, 12)
        twd = d.textlength(str(n), font=f)
        d.text((x0 + 15 - twd / 2, y + 8), str(n), font=f,
               fill=(255, 255, 255))
        text(d, (x0 + 30, y + 8), f"{reg} · {beat}", font(SANS_B, 10),
             fill=RED)
        pw = pill(d, x0 + tw - 78, y + 6, p)
        # headline
        hl = wrap(d, head, font(SERIF, 21), tw - 14)
        yy = y + 28
        for ln in hl[:3]:
            text(d, (x0 + 7, yy), ln, font(SERIF, 21))
            yy += 23
        # scene
        sy = yy + 2
        sh = y + th - 52 - sy
        draw_scene(img, scene, x0 + 7, sy, tw - 14, sh)
        # deck
        dy = y + th - 48
        for j, ln in enumerate(wrap(d, deck, font(SANS, 10), tw - 14)):
            text(d, (x0 + 7, dy + j * 12), ln, font(SANS, 10))
        text(d, (x0 + tw - 7, y + th - 13), src, font(SANS, 8),
             fill=GREY, anchor="ra")

    # ---- big numbers strip
    y = 346
    d.rectangle([M, y, W - M, y + 36], fill=LIGHT, outline=INK, width=1)
    bw = (W - 2 * M) / 6.0
    for i, (num, lab) in enumerate(D.BIG_NUMBERS):
        cx = M + i * bw
        text(d, (cx + bw / 2, y + 3), num, font(SERIF, 20), fill=RED,
             anchor="ma")
        text(d, (cx + bw / 2, y + 25), lab, font(SANS_B, 7), anchor="ma")
        if i:
            d.line([(cx, y + 4), (cx, y + 32)], fill=GREY, width=1)

    # ---- pictured panels 4-13 (2 rows x 5)
    y = 388
    pw = int((W - 2 * M - 16) / 5.0)
    ph = 104
    for row in range(2):
        for col in range(5):
            st = D.PANELS[row * 5 + col]
            n, reg, beat, head, deck, p, src, scene, lon, lat = st
            x0 = int(M + col * (pw + 4))
            yy = y + row * (ph + 4)
            d.rectangle([x0, yy, x0 + pw, yy + ph], outline=INK, width=1,
                        fill=(255, 255, 255))
            # header: number + kicker + pill
            d.ellipse([x0 + 4, yy + 4, x0 + 18, yy + 18], fill=RED)
            f = font(SANS_B, 9)
            twd = d.textlength(str(n), font=f)
            d.text((x0 + 11 - twd / 2, yy + 6), str(n), font=f,
                   fill=(255, 255, 255))
            text(d, (x0 + 22, yy + 6), reg, font(SANS_B, 8),
                 fill=REGION_COLORS[reg])
            pill(d, x0 + pw - 62, yy + 4, p)
            # headline (2 lines max)
            hl = wrap(d, head, font(SERIF, 12), pw - 10)
            hy = yy + 22
            for ln in hl[:2]:
                text(d, (x0 + 5, hy), ln, font(SERIF, 12))
                hy += 14
            # scene
            sy = hy + 1
            sh = yy + ph - 28 - sy
            if sh >= 12:
                draw_scene(img, scene, x0 + 5, sy, pw - 10, sh)
            # deck, up to two lines
            dl = wrap(d, deck, font(SANS, 8), pw - 10)
            for j, ln in enumerate(dl[:2]):
                text(d, (x0 + 5, yy + ph - 26 + j * 11), ln,
                     font(SANS, 8), fill=GREY)

    # ---- ALSO list 14-35
    y = 608
    d.rectangle([M, y, W - M, y + 18], fill=NAVY)
    text(d, (M + 8, y + 4), "ALSO ON THURSDAY 3 DECEMBER — STORIES 14–35",
         font(SANS_B, 10), fill=(255, 255, 255))
    y += 22
    colw = (W - 2 * M) / 2.0
    for i, (n, reg, head, src) in enumerate(D.ALSO):
        col = i // 11
        row = i % 11
        x0 = M + col * colw
        yy = y + row * 11
        line = f"{n}. {reg} — {head}"
        # trim to fit column
        f = font(SANS, 9)
        while d.textlength(line, font=f) > colw - 52 and len(line) > 20:
            line = line[:-1]
        text(d, (x0, yy), line, f)
        text(d, (x0 + colw - 46, yy), src, font(SANS, 8), fill=GREY)

    # ---- map + region bar
    y = 756
    map_w = 500
    text(d, (M, y), "WHERE IT HAPPENED", font(SANS_B, 11))
    text(d, (M + 150, y), "Pins 1–13 mark the pictured stories; 8 is in orbit",
         font(SANS, 9), fill=GREY)
    draw_map(d, M, y + 16, map_w, 118, D.TRIO + D.PANELS)
    # region bar (right)
    rx = M + map_w + 14
    rw = W - M - rx
    text(d, (rx, y), "STORIES BY REGION — TOTAL 35", font(SANS_B, 11))
    by = y + 18
    for reg, cnt in D.REGIONS:
        text(d, (rx, by), reg, font(SANS_B, 9))
        bx = rx + 108
        bw = (rw - 150) * cnt / 7.0
        d.rectangle([bx, by, bx + bw, by + 10],
                    fill=REGION_COLORS[reg])
        text(d, (bx + bw + 4, by), str(cnt), font(SANS_B, 10))
        by += 15
    # no region above one third
    text(d, (rx, by + 2), "No region above one third of the 35 stories.",
         font(SANS_I, 9), fill=GREY)

    # ---- DATE CHECK
    y = 892
    d.rectangle([M, y, W - M, y + 80], outline=RED, width=2, fill=(255, 250, 245))
    text(d, (M + 8, y + 4), "DATE CHECK — WHAT IS NOT TODAY'S NEWS",
         font(SANS_B, 11), fill=RED)
    by = y + 20
    half = (len(D.DATE_CHECK) + 1) // 2
    for col in range(2):
        for i in range(half):
            idx = col * half + i
            if idx >= len(D.DATE_CHECK):
                break
            xx = M + 10 + col * ((W - 2 * M) // 2)
            text(d, (xx, by + i * 15), "•  " + D.DATE_CHECK[idx],
                 font(SANS, 9))

    # ---- footer
    y = 978
    d.line([(M, y), (W - M, y)], fill=INK, width=1)
    text(d, (M, y + 5), D.FOOTER_ASSERTION, font(SANS_B, 10))
    text(d, (W - M, y + 5), D.CUTOFF, font(SANS_B, 9), fill=RED,
         anchor="ra")
    text(d, (M, y + 19), D.HOW_SURE, font(SANS, 9), fill=GREY)
    text(d, (M, y + 32), D.SOURCES_LINE, font(SANS, 8), fill=GREY)
    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render(out)
    print("wrote", out, os.path.getsize(out), "bytes")
