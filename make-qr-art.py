#!/usr/bin/env python3
"""Generate QR-ART for Mystery Brains — the artwork IS the QR code.

80's idea (2026-11-28): "These images could be QR codes themselves as each
brain should be unique." Each brain gets a one-off scannable artwork whose
code delivers THAT BRAIN directly (not the landing page):

  Cooper -> https://veritaso.github.io/mystery-brains/db-cooper-brain.html
  Zodiac -> https://veritaso.github.io/mystery-brains/zodiac-brain.html

Design language (sphere-brain visual grammar):
  * QR at error-correction level H (30% tolerance buys the art room).
  * Modules rendered as DOTS, coloured by radial ring from the brain's own
    ring palette (points-on-rings, like the brains themselves), darkened to
    scanner-safe luminance. Dot radius is 0.55 of the module pitch — the
    dots just overlap into scalloped modules; at 0.46 OpenCV's detector
    turned positionally flaky at full resolution (same pixels passing or
    failing by a few px of placement), and the scan does not negotiate.
  * Finder + alignment patterns rendered as RINGED TARGETS — concentric
    rings with the standard scanline ratios preserved (1:1:3:1:1 finder,
    1:1:1:1:1 alignment). NOTE, learned at the decode gate: pure concentric
    CIRCLES for the finders break OpenCV's contour-based detector outright,
    so the finder rings are rounded squares around a circular core — the
    ringed-target look survives, the scan does not negotiate.
  * A small centre emblem (<= ~5% of code area) rides on the EC-H margin:
    Cooper = gold "?", Zodiac = the cross-circle from his own letters.
  * Light field is warm parchment on the dark page card (#101418).

Every render is decode-verified (if cv2 / zxingcpp are importable) at
1080 / 540 / 270 px and after a JPEG q85 re-encode (Instagram recompresses).
A pretty code that does not scan is a failure — the script exits non-zero
if any check fails.

Usage:
  python3 make-qr-art.py                 # build + verify both launch brains
  python3 make-qr-art.py --case cooper   # just one
  python3 make-qr-art.py --name "THE SOMERTON MAN BRAIN" \
      --url https://veritaso.github.io/mystery-brains/somerton-brain.html \
      --palette "#e8c15a,#5aa2e8,#4cc38a,#d4a373,#e88bb0,#b388eb,#6ee7c8" \
      --emblem question --out somerton-qr-art.png

Dependencies: segno, pillow  (+ opencv-python-headless / zxing-cpp to verify)
"""
from __future__ import annotations

import argparse
import colorsys
import io
import math
import os
import sys

import segno
from PIL import Image, ImageDraw, ImageFont

# --------------------------------------------------------------------------
# Constants — the Mystery Brains card system
# --------------------------------------------------------------------------
PAGE_BG = (16, 20, 24)          # #101418
GOLD = (255, 209, 102)          # #ffd166
PAPER_TEXT = (242, 244, 246)    # #f2f4f6
MUTED = (138, 147, 165)         # #8a93a5
PARCHMENT = (243, 234, 211)     # light field the code sits on
PARCHMENT_HI = (249, 243, 225)  # emblem badge fill
NEAR_BLACK = (20, 16, 10)       # finder targets / glyphs
RING_LINE = (226, 213, 182)     # faint rings on the parchment margins
CARD_RING = (30, 38, 48)        # faint rings on the dark card

BASE_URL = "https://veritaso.github.io/mystery-brains/"

# Ring palettes, innermost ring -> outermost, from each brain's own
# *-ring-styles.json (study/case-brain-*/). Order matters: module colour is
# assigned by radial distance from the code centre, ring by ring.
CASES = {
    "cooper": {
        "name": "THE D.B. COOPER BRAIN",
        "url": BASE_URL + "db-cooper-brain.html",
        "palette": ["#e8c15a", "#5aa2e8", "#4cc38a", "#d4a373",
                    "#e88bb0", "#b388eb", "#6ee7c8"],
        "emblem": "question",
        "out": "cooper-qr-art.png",
    },
    "zodiac": {
        "name": "THE ZODIAC BRAIN",
        "url": BASE_URL + "zodiac-brain.html",
        "palette": ["#e8c15a", "#5aa2e8", "#6ee7c8", "#4cc38a",
                    "#e88bb0", "#d4a373", "#b388eb"],
        "emblem": "zodiac",
        "out": "zodiac-qr-art.png",
    },
}

SS = 4                      # supersample factor (draw at 4x, downscale)
SIZE = 1080                 # final canvas, px
FIELD = (105, 192, 975, 992)  # parchment field, final-scale coords
QR_SIDE = 760               # QR square incl. quiet zone, final-scale px
HEADLINE = "SCAN TO OPEN THE BRAIN"
HANDLE = "@nyx.casebrains"

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def darken_to(hexcol: str, target_lum: float) -> tuple[int, int, int]:
    """Scale a palette colour down (hue preserved) to a scanner-safe
    relative luminance so coloured dots still binarise as 'dark'."""
    r, g, b = (c / 255.0 for c in hex_rgb(hexcol))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if lum <= target_lum:
        return hex_rgb(hexcol)
    # scale in a gamma-ish space: simple linear scale of sRGB values,
    # iterated because luminance of scaled sRGB is not linear in the scale.
    scale = target_lum / lum
    for _ in range(3):
        r2, g2, b2 = r * scale, g * scale, b * scale
        lum2 = 0.2126 * r2 + 0.7152 * g2 + 0.0722 * b2
        if lum2 <= target_lum:
            break
        scale *= target_lum / lum2
    h, s, v = colorsys.rgb_to_hsv(r * scale, g * scale, b * scale)
    s = min(1.0, s * 1.15)  # keep the hue identity vivid after darkening
    r3, g3, b3 = colorsys.hsv_to_rgb(h, s, v)
    return (round(r3 * 255), round(g3 * 255), round(b3 * 255))


def draw_spaced(draw: ImageDraw.ImageDraw, cx: float, y: float, text: str,
                font: ImageFont.FreeTypeFont, fill, spacing: float) -> None:
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + spacing


# --------------------------------------------------------------------------
# QR geometry helpers
# --------------------------------------------------------------------------
def finder_zones(n: int) -> list[tuple[int, int]]:
    """Top-left corners of the three 7x7 finder patterns (module coords)."""
    return [(0, 0), (n - 7, 0), (0, n - 7)]


def in_finder(r: int, c: int, n: int) -> bool:
    return any(zc <= c < zc + 7 and zr <= r < zr + 7
               for zc, zr in finder_zones(n))


def find_alignment(matrix) -> list[tuple[int, int]]:
    """Locate 5x5 alignment patterns by their exact module signature,
    excluding anything touching the finder/separator zones."""
    n = len(matrix)
    sig = [[1, 1, 1, 1, 1],
           [1, 0, 0, 0, 1],
           [1, 0, 1, 0, 1],
           [1, 0, 0, 0, 1],
           [1, 1, 1, 1, 1]]
    found = []
    for r in range(n - 4):
        for c in range(n - 4):
            if all(matrix[r + dr][c + dc] == sig[dr][dc]
                   for dr in range(5) for dc in range(5)):
                # skip candidates overlapping an 8x8 finder+separator zone
                if any(not (c + 4 < zc - 1 or c > zc + 7 or
                            r + 4 < zr - 1 or r > zr + 7)
                       for zc, zr in finder_zones(n)):
                    continue
                found.append((r + 2, c + 2))  # centre module
    return found


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------
def render(case: dict) -> Image.Image:
    qr = segno.make(case["url"], error="h")
    matrix = [[int(v) for v in row] for row in qr.matrix]
    n = len(matrix)
    border = 4                       # quiet zone, modules
    cells = n + 2 * border
    print(f"  {case['name']}: QR version {qr.version}, "
          f"{n}x{n} modules, EC-H")

    W = SIZE * SS
    img = Image.new("RGB", (W, W), PAGE_BG)
    d = ImageDraw.Draw(img)

    def X(v: float) -> float:        # final-scale -> supersampled
        return v * SS

    # -- faint ring motif on the dark card, centred on the field ----------
    fx0, fy0, fx1, fy1 = FIELD
    fcx, fcy = (fx0 + fx1) / 2, (fy0 + fy1) / 2
    for rad in (430, 500, 565):
        d.ellipse([X(fcx - rad), X(fcy - rad), X(fcx + rad), X(fcy + rad)],
                  outline=CARD_RING, width=2 * SS)

    # -- parchment field ---------------------------------------------------
    d.rounded_rectangle([X(fx0), X(fy0), X(fx1), X(fy1)],
                        radius=X(46), fill=PARCHMENT)

    # faint brain rings on the parchment margins only — drawn on their own
    # layer and clipped to the field shape (unclipped, the big circles
    # spilled over the headline and the handle text), then erased inside
    # the QR square below so the quiet zone stays pure
    ring_layer = Image.new("RGB", (W, W), PARCHMENT)
    rd = ImageDraw.Draw(ring_layer)
    for i, rad in enumerate((110, 160, 210, 260, 310, 360)):
        pastel = hex_rgb(case["palette"][i % len(case["palette"])])
        col = tuple(round(p * 0.42 + pc * 0.58)
                    for p, pc in zip(pastel, PARCHMENT))
        rd.ellipse([X(fcx - rad), X(fcy - rad), X(fcx + rad), X(fcy + rad)],
                   outline=col, width=2 * SS)
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [X(fx0), X(fy0), X(fx1), X(fy1)], radius=X(46), fill=255)
    img.paste(ring_layer, (0, 0), mask)

    # -- QR square geometry -------------------------------------------------
    qx0 = fcx - QR_SIDE / 2
    qy0 = fcy - QR_SIDE / 2
    cell = QR_SIDE / cells
    # pure parchment inside the square (protects quiet zone + light modules)
    d.rectangle([X(qx0), X(qy0), X(qx0 + QR_SIDE), X(qy0 + QR_SIDE)],
                fill=PARCHMENT)

    def module_xy(r: int, c: int) -> tuple[float, float]:
        """Centre of module (r, c) in final-scale px."""
        return (qx0 + (c + border + 0.5) * cell,
                qy0 + (r + border + 0.5) * cell)

    # ring colours, darkened to graded luminances (inner rings darkest)
    ring_rgbs = [darken_to(col, lum) for col, lum in
                 zip(case["palette"], (0.13, 0.16, 0.15, 0.19, 0.20, 0.17, 0.18))]
    n_rings = len(ring_rgbs)
    half_diag = (n / 2) * math.sqrt(2)

    def ring_colour(r: int, c: int):
        dist = math.hypot(r - (n - 1) / 2, c - (n - 1) / 2)
        idx = min(n_rings - 1, int(dist / half_diag * n_rings * 1.18))
        return ring_rgbs[idx]

    alignment = find_alignment(matrix)
    align_set = set()
    for ar, ac in alignment:
        for dr in range(-2, 3):
            for dc in range(-2, 3):
                align_set.add((ar + dr, ac + dc))

    dot_r = cell * 0.55  # overlap = contour-detector margin (see docstring)
    # -- data / timing / format modules as coloured dots --------------------
    for r in range(n):
        for c in range(n):
            if not matrix[r][c]:
                continue
            if in_finder(r, c, n) or (r, c) in align_set:
                continue
            x, y = module_xy(r, c)
            col = ring_colour(r, c)
            d.ellipse([X(x - dot_r), X(y - dot_r), X(x + dot_r), X(y + dot_r)],
                      fill=col)

    # -- finder patterns as ringed targets (1:1:3:1:1 preserved) ------------
    # Concentric rounded-square rings + a circular core. Pure circles fail
    # OpenCV's detector (see module docstring); this keeps the target look.
    for zc, zr in finder_zones(n):
        x, y = module_xy(zr + 3, zc + 3)
        for half, col in ((3.5, NEAR_BLACK), (2.5, PARCHMENT)):
            hh = half * cell
            d.rounded_rectangle([X(x - hh), X(y - hh), X(x + hh), X(y + hh)],
                                radius=X(cell * 0.9), fill=col)
        rr = 1.5 * cell
        d.ellipse([X(x - rr), X(y - rr), X(x + rr), X(y + rr)],
                  fill=NEAR_BLACK)

    # -- alignment patterns as mini ringed targets (1:1:1:1:1) ---------------
    for ar, ac in alignment:
        x, y = module_xy(ar, ac)
        for half, col in ((2.5, NEAR_BLACK), (1.5, PARCHMENT)):
            hh = half * cell
            d.rounded_rectangle([X(x - hh), X(y - hh), X(x + hh), X(y + hh)],
                                radius=X(cell * 0.55), fill=col)
        rr = 0.55 * cell
        d.ellipse([X(x - rr), X(y - rr), X(x + rr), X(y + rr)],
                  fill=NEAR_BLACK)

    # -- centre emblem (EC-H margin) ------------------------------------------
    badge_r = QR_SIDE * 0.105
    bx, by = fcx, fcy
    d.ellipse([X(bx - badge_r), X(by - badge_r),
               X(bx + badge_r), X(by + badge_r)],
              fill=PARCHMENT_HI, outline=NEAR_BLACK, width=3 * SS)
    if case["emblem"] == "zodiac":
        # the cross-circle from the Zodiac's own letters (public record)
        gr = badge_r * 0.52
        ext = badge_r * 0.80
        wdt = max(3 * SS, int(X(badge_r * 0.11)))
        d.ellipse([X(bx - gr), X(by - gr), X(bx + gr), X(by + gr)],
                  outline=NEAR_BLACK, width=wdt)
        d.line([X(bx - ext), X(by), X(bx + ext), X(by)],
               fill=NEAR_BLACK, width=wdt)
        d.line([X(bx), X(by - ext), X(bx), X(by + ext)],
               fill=NEAR_BLACK, width=wdt)
    elif case["emblem"] == "compass":
        # an eight-point compass star inside a thin ring (Earhart)
        gr = badge_r * 0.78
        wdt = max(3 * SS, int(X(badge_r * 0.07)))
        d.ellipse([X(bx - gr), X(by - gr), X(bx + gr), X(by + gr)],
                  outline=NEAR_BLACK, width=wdt)
        pts = []
        for k in range(16):
            ang = math.pi / 2 - k * math.pi / 8
            if k % 4 == 0:
                rad = badge_r * 0.68      # cardinal tips
            elif k % 2 == 0:
                rad = badge_r * 0.44      # diagonal tips
            else:
                rad = badge_r * 0.16      # valleys
            pts.append((X(bx + rad * math.cos(ang)),
                        X(by - rad * math.sin(ang))))
        d.polygon(pts, fill=NEAR_BLACK)
    elif case["emblem"] == "book":
        # an open book — two pages off a centre spine (Somerton: the
        # Rubaiyat left in a stranger's car; a book, nothing more)
        wdt = max(3 * SS, int(X(badge_r * 0.10)))
        lx, rx, cx0 = bx - badge_r * 0.66, bx + badge_r * 0.66, bx
        top, mid, bot = by - badge_r * 0.38, by - badge_r * 0.50, by + badge_r * 0.40
        left = [(X(lx), X(top)), (X(cx0), X(mid)),
                (X(cx0), X(bot)), (X(lx), X(bot - badge_r * 0.12))]
        right = [(X(rx), X(top)), (X(cx0), X(mid)),
                 (X(cx0), X(bot)), (X(rx), X(bot - badge_r * 0.12))]
        d.polygon(left, outline=NEAR_BLACK, width=wdt)
        d.polygon(right, outline=NEAR_BLACK, width=wdt)
        for dy in (-0.14, 0.08):
            d.line([X(lx + badge_r * 0.13), X(by + badge_r * dy),
                    X(cx0 - badge_r * 0.13), X(by + badge_r * (dy - 0.07))],
                   fill=NEAR_BLACK, width=max(2 * SS, wdt // 2))
            d.line([X(cx0 + badge_r * 0.13), X(by + badge_r * (dy - 0.07)),
                    X(rx - badge_r * 0.13), X(by + badge_r * dy)],
                   fill=NEAR_BLACK, width=max(2 * SS, wdt // 2))
    elif case["emblem"] == "frame":
        # a framed picture — gilt frame, a hill and a sun inside
        # (Mona Lisa: the painting itself, drawn as plainly as a mark can)
        wdt = max(3 * SS, int(X(badge_r * 0.10)))
        fx, fy = badge_r * 0.62, badge_r * 0.52
        d.rectangle([X(bx - fx), X(by - fy), X(bx + fx), X(by + fy)],
                    outline=NEAR_BLACK, width=wdt)
        ix, iy = fx * 0.72, fy * 0.68
        d.rectangle([X(bx - ix), X(by - iy), X(bx + ix), X(by + iy)],
                    outline=NEAR_BLACK, width=max(2 * SS, wdt // 2))
        sr = badge_r * 0.16
        sx, sy = bx - ix * 0.42, by - iy * 0.34
        d.ellipse([X(sx - sr), X(by - iy * 0.34 - sr),
                   X(sx + sr), X(by - iy * 0.34 + sr)], fill=NEAR_BLACK)
        base = by + iy
        d.polygon([(X(bx - ix), X(base)), (X(bx - ix * 0.05), X(by + iy * 0.05)),
                   (X(bx + ix * 0.45), X(base))], fill=NEAR_BLACK)
        d.polygon([(X(bx + ix * 0.25), X(base)), (X(bx + ix * 0.68),
                    X(by + iy * 0.30)), (X(bx + ix), X(base))], fill=NEAR_BLACK)
    elif case["emblem"] == "tent":
        # a tent triangle with its door — the shelter on the slope
        # (Dyatlov: drawn plainly, a camp mark, no spectacle)
        wdt = max(3 * SS, int(X(badge_r * 0.11)))
        apex = (X(bx), X(by - badge_r * 0.58))
        bl = (X(bx - badge_r * 0.68), X(by + badge_r * 0.46))
        br = (X(bx + badge_r * 0.68), X(by + badge_r * 0.46))
        d.polygon([apex, bl, br], outline=NEAR_BLACK, width=wdt)
        door_top = (X(bx), X(by - badge_r * 0.02))
        door_l = (X(bx - badge_r * 0.30), X(by + badge_r * 0.46))
        door_r = (X(bx + badge_r * 0.30), X(by + badge_r * 0.46))
        d.line([door_top, door_l], fill=NEAR_BLACK, width=wdt)
        d.line([door_top, door_r], fill=NEAR_BLACK, width=wdt)
    elif case["emblem"] == "house":
        # a farmhouse — walls, roof, one door (Hinterkaifeck: the farm
        # itself, drawn plainly; a house, nothing more)
        wdt = max(3 * SS, int(X(badge_r * 0.11)))
        hw, top, bot = badge_r * 0.58, by - badge_r * 0.02, by + badge_r * 0.52
        apex = (X(bx), X(by - badge_r * 0.62))
        eave_l = (X(bx - badge_r * 0.74), X(top))
        eave_r = (X(bx + badge_r * 0.74), X(top))
        d.line([apex, eave_l], fill=NEAR_BLACK, width=wdt)
        d.line([apex, eave_r], fill=NEAR_BLACK, width=wdt)
        d.line([X(bx - hw), X(bot), X(bx - hw), X(top)], fill=NEAR_BLACK, width=wdt)
        d.line([X(bx + hw), X(bot), X(bx + hw), X(top)], fill=NEAR_BLACK, width=wdt)
        d.line([X(bx - hw), X(bot), X(bx + hw), X(bot)], fill=NEAR_BLACK, width=wdt)
        dw = badge_r * 0.17
        d.line([X(bx - dw), X(bot), X(bx - dw), X(by + badge_r * 0.14)],
               fill=NEAR_BLACK, width=max(2 * SS, wdt // 2))
        d.line([X(bx + dw), X(bot), X(bx + dw), X(by + badge_r * 0.14)],
               fill=NEAR_BLACK, width=max(2 * SS, wdt // 2))
        d.line([X(bx - dw), X(by + badge_r * 0.14), X(bx + dw),
                X(by + badge_r * 0.14)], fill=NEAR_BLACK,
               width=max(2 * SS, wdt // 2))
    elif case["emblem"] == "giltframe":
        # an empty gilt picture frame — gold double frame, nothing
        # inside (Gardner: the frames still hang, empty, by the will)
        gw = darken_to("#ffd166", 0.30)
        wdt = max(3 * SS, int(X(badge_r * 0.13)))
        fx, fy = badge_r * 0.64, badge_r * 0.54
        d.rectangle([X(bx - fx), X(by - fy), X(bx + fx), X(by + fy)],
                    outline=gw, width=wdt)
        ix, iy = fx * 0.70, fy * 0.66
        d.rectangle([X(bx - ix), X(by - iy), X(bx + ix), X(by + iy)],
                    outline=gw, width=max(2 * SS, wdt // 2))
    elif case["emblem"] == "farmhouse":
        # a farmhouse with a silo — walls, pitched roof, chimney, and
        # the round silo beside it (Villisca: the house on East 2nd
        # Street, drawn plainly; a house, nothing more)
        wdt = max(3 * SS, int(X(badge_r * 0.10)))
        hw, top, bot = badge_r * 0.42, by - badge_r * 0.02, by + badge_r * 0.52
        apex = (X(bx - badge_r * 0.18), X(by - badge_r * 0.60))
        eave_l = (X(bx - badge_r * 0.60), X(top))
        eave_r = (X(bx + badge_r * 0.26), X(top))
        d.line([apex, eave_l], fill=NEAR_BLACK, width=wdt)
        d.line([apex, eave_r], fill=NEAR_BLACK, width=wdt)
        # chimney
        chx, chw = bx + badge_r * 0.02, badge_r * 0.13
        d.line([X(chx), X(by - badge_r * 0.40), X(chx), X(by - badge_r * 0.62)],
               fill=NEAR_BLACK, width=wdt)
        d.line([X(chx + chw), X(by - badge_r * 0.44), X(chx + chw),
                X(by - badge_r * 0.62)], fill=NEAR_BLACK, width=wdt)
        d.line([X(chx), X(by - badge_r * 0.62), X(chx + chw),
                X(by - badge_r * 0.62)], fill=NEAR_BLACK, width=wdt)
        # house body
        hl, hr = bx - badge_r * 0.18 - hw, bx - badge_r * 0.18 + hw
        d.line([X(hl), X(bot), X(hl), X(top)], fill=NEAR_BLACK, width=wdt)
        d.line([X(hr), X(bot), X(hr), X(top)], fill=NEAR_BLACK, width=wdt)
        d.line([X(hl), X(bot), X(bx + badge_r * 0.78), X(bot)],
               fill=NEAR_BLACK, width=wdt)
        dw = badge_r * 0.13
        dcx = bx - badge_r * 0.18
        d.line([X(dcx - dw), X(bot), X(dcx - dw), X(by + badge_r * 0.16)],
               fill=NEAR_BLACK, width=max(2 * SS, wdt // 2))
        d.line([X(dcx + dw), X(bot), X(dcx + dw), X(by + badge_r * 0.16)],
               fill=NEAR_BLACK, width=max(2 * SS, wdt // 2))
        d.line([X(dcx - dw), X(by + badge_r * 0.16), X(dcx + dw),
                X(by + badge_r * 0.16)], fill=NEAR_BLACK,
               width=max(2 * SS, wdt // 2))
        # silo: two verticals and a domed cap, right of the house
        sl, sr = bx + badge_r * 0.46, bx + badge_r * 0.74
        stop = by - badge_r * 0.18
        d.line([X(sl), X(bot), X(sl), X(stop)], fill=NEAR_BLACK, width=wdt)
        d.line([X(sr), X(bot), X(sr), X(stop)], fill=NEAR_BLACK, width=wdt)
        d.arc([X(sl), X(stop - badge_r * 0.14), X(sr), X(stop + badge_r * 0.14)],
              start=180, end=360, fill=NEAR_BLACK, width=wdt)
    elif case["emblem"] == "cro":
        # the letters carved on the post — CRO, the colony's whole
        # surviving message in its short form (Roanoke)
        font = load_font(int(X(badge_r * 0.66)))
        d.text((X(bx), X(by)), "CRO", font=font,
               fill=darken_to("#ffd166", 0.30), anchor="mm")
    elif case["emblem"] == "year1888":
        # the year itself, in the same dark gold as the "?" mark (Ripper)
        font = load_font(int(X(badge_r * 0.62)))
        d.text((X(bx), X(by)), "1888", font=font,
               fill=darken_to("#ffd166", 0.30), anchor="mm")
    else:  # "question" — the Mystery Brains mark
        font = load_font(int(X(badge_r * 1.30)))
        d.text((X(bx), X(by)), "?", font=font,
               fill=darken_to("#ffd166", 0.30), anchor="mm")

    # -- card typography -------------------------------------------------------
    name_font = load_font(int(X(37)))
    draw_spaced(d, X(540), X(64), case["name"], name_font, GOLD, X(7))
    head_font = load_font(int(X(57)))
    d.text((X(540), X(112)), HEADLINE, font=head_font,
           fill=PAPER_TEXT, anchor="ma")
    foot_font = load_font(int(X(29)))
    d.text((X(540), X(1012)), case.get("handle", HANDLE), font=foot_font,
           fill=MUTED, anchor="ma")

    return img.resize((SIZE, SIZE), Image.LANCZOS)


# --------------------------------------------------------------------------
# Verification — the hard gate
# --------------------------------------------------------------------------
def decode_all(img: Image.Image) -> dict[str, str | None]:
    """Decode with every available engine; return {engine: text|None}."""
    results: dict[str, str | None] = {}
    try:
        import cv2
        import numpy as np
        arr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        det = cv2.QRCodeDetector()
        text, _pts, _ = det.detectAndDecode(arr)
        results["opencv"] = text or None
    except Exception as exc:  # pragma: no cover
        results["opencv"] = f"ERROR {exc}"
    try:
        import zxingcpp
        found = zxingcpp.read_barcodes(img)
        results["zxing"] = found[0].text if found else None
    except Exception as exc:  # pragma: no cover
        results["zxing"] = f"ERROR {exc}"
    return results


def verify(img: Image.Image, url: str, label: str) -> bool:
    ok = True
    variants = {}
    variants["1080"] = img
    variants["540"] = img.resize((540, 540), Image.LANCZOS)
    variants["270"] = img.resize((270, 270), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=85)
    buf.seek(0)
    variants["jpeg-q85"] = Image.open(buf).convert("RGB")
    for size, variant in variants.items():
        res = decode_all(variant)
        for engine, text in res.items():
            good = (text == url)
            ok = ok and good
            shown = text if text else "(no decode)"
            print(f"    [{label} {size:>8} {engine:>6}] "
                  f"{'OK ' if good else 'FAIL'} {shown}")
    return ok


# --------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--case", choices=list(CASES), help="build one case")
    ap.add_argument("--name")
    ap.add_argument("--url")
    ap.add_argument("--palette", help="comma-separated hex colours, "
                                      "innermost ring first")
    ap.add_argument("--emblem", choices=["question", "zodiac", "compass",
                                         "year1888", "book", "tent", "frame",
                                         "house", "cro", "giltframe",
                                         "farmhouse", "none"],
                    default="question")
    ap.add_argument("--handle", help="footer handle line "
                                     "(default @nyx.casebrains)")
    ap.add_argument("--out")
    ap.add_argument("--no-verify", action="store_true")
    args = ap.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "posts")

    if args.url:
        cases = [{
            "name": args.name or "MYSTERY BRAIN",
            "url": args.url,
            "palette": (args.palette.split(",") if args.palette
                        else CASES["cooper"]["palette"]),
            "emblem": args.emblem,
            "handle": args.handle or HANDLE,
            "out": args.out or "custom-qr-art.png",
        }]
    elif args.case:
        cases = [CASES[args.case]]
    else:
        cases = list(CASES.values())

    all_ok = True
    for case in cases:
        if case["emblem"] == "none":
            case = {**case, "emblem": "question"}
        print(f"Building {case['out']} -> {case['url']}")
        img = render(case)
        path = os.path.join(out_dir, case["out"])
        img.save(path)
        print(f"  saved {path} ({os.path.getsize(path):,} bytes)")
        if not args.no_verify:
            all_ok = verify(img, case["url"], case["out"]) and all_ok
    print("ALL DECODE CHECKS PASSED" if all_ok else "DECODE FAILURES — "
          "do not ship")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
