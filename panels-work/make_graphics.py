#!/usr/bin/env python3
"""Designed graphics for the Hinterkaifeck + Roanoke launch:
panel 01 covers, panel 20 QR cards, and the 1080x1920 posters —
replicating the established launch design (see posts/dyatlov-poster.png
and posts/dyatlov-panels/01.png)."""
import math, os, random, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = "/home/hatch/workspace/mystery-brains"
STUDY = "/home/hatch/workspace/battle-training/study"
BG = (16, 20, 24)
GOLD = (232, 193, 90)
WHITE = (242, 244, 246)
MUTED = (138, 147, 165)
FAINT = (150, 168, 188)
BLUE = (142, 202, 230)
RING_LINE = (44, 58, 72)

FD = "/usr/share/fonts/truetype/liberation"
def F(name, size): return ImageFont.truetype(os.path.join(FD, name), size)
BOLD = "LiberationSans-Bold.ttf"; REG = "LiberationSans-Regular.ttf"; OBL = "LiberationSans-Italic.ttf"

def spaced_left(draw, x, y, text, font, fill, spacing):
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + spacing

def spaced(draw, cx, y, text, font, fill, spacing):
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + spacing
    return total

def centred(draw, cx, y, text, font, fill):
    w = draw.textlength(text, font=font)
    draw.text((cx - w / 2, y), text, font=font, fill=fill)
    return w

def wrap_px(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# ---------------------------------------------------------------- covers
def cover(name, title, year, hook_lines, framing, counts, palette, title_size):
    img = Image.new("RGB", (1080, 1350), BG)
    d = ImageDraw.Draw(img)
    cx, cy = 540, 560
    radii = [85 + i * 74 for i in range(7)]
    for r in radii:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RING_LINE, width=2)
    rng = random.Random(hash(name) & 0xFFFF)
    for i, r in enumerate(radii):
        col = tuple(int(palette[i][j:j + 2], 16) for j in (1, 3, 5))
        for k in range(3):
            a = rng.uniform(0, 2 * math.pi)
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=col)
    gold = tuple(int("#e8c15a"[j:j + 2], 16) for j in (1, 3, 5))
    d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=gold)
    spaced(d, 540, 218, "MYSTERY BRAINS", F(BOLD, 44), GOLD, 14)
    centred(d, 540, 668, title, F(BOLD, title_size), WHITE)
    centred(d, 540, 668 + title_size + 18, year, F(BOLD, 62), GOLD)
    ry = 668 + title_size + 18 + 108
    d.line([390, ry, 690, ry], fill=(60, 72, 84), width=2)
    hy = ry + 42
    for line in hook_lines:
        centred(d, 540, hy, line, F(BOLD, 50), WHITE)
        hy += 68
    centred(d, 540, hy + 16, framing, F(REG, 33), (147, 178, 198))
    spaced(d, 540, hy + 84, counts, F(BOLD, 29), FAINT, 5)
    centred(d, 540, hy + 138, "@nyx.casebrains", F(REG, 40), MUTED)
    out = f"{REPO}/posts/{name}-panels/01.png"
    img.save(out); print("cover", out, os.path.getsize(out))

def qr_card(name):
    art = Image.open(f"{REPO}/posts/{name}-qr-art.png").convert("RGB")
    img = Image.new("RGB", (1080, 1350), BG)
    img.paste(art, (0, 135))
    out = f"{REPO}/posts/{name}-panels/20.png"
    img.save(out); print("qr card", out, os.path.getsize(out))

# ---------------------------------------------------------------- posters
def poster(name, title, year, tagline, counts, story, evidence, openq,
           honesty, sphere_img, title_size):
    # Layout measured off posts/dyatlov-poster.png (band analysis):
    # kicker 30px @46, title @118, year 46px, tagline 36px, sphere ~350,
    # counts 33px, section headers 30px letterspaced, entries 30px lh34,
    # questions 32px, footer QR 185px @1700.
    M = 70; W = 1080 - 2 * M
    for entry_size in (30, 28, 27, 26):
        img = Image.new("RGB", (1080, 1920), BG)
        d = ImageDraw.Draw(img)
        spaced(d, 540, 46, "MYSTERY BRAINS", F(BOLD, 30), GOLD, 11)
        centred(d, 540, 112, title, F(BOLD, title_size), WHITE)
        year_y = 112 + title_size + 12
        centred(d, 540, year_y, year, F(BOLD, 46), GOLD)
        tag_y = year_y + 64
        centred(d, 540, tag_y, tagline, F(REG, 36), WHITE)
        rule_y = tag_y + 52
        d.line([55, rule_y, 1025, rule_y], fill=(50, 60, 70), width=2)
        S = 348
        sp = sphere_img.resize((S, S))
        img.paste(sp, (540 - S // 2, rule_y + 14), sp)
        centred(d, 540, rule_y + 376, counts, F(REG, 33), BLUE)

        ef, elf = F(REG, entry_size), F(BOLD, entry_size)
        lh = entry_size + 5
        def section(header, entries, y):
            spaced_left(d, M, y, header, F(BOLD, 30), GOLD, 9)
            y += 38
            d.line([M, y, 1080 - M, y], fill=(50, 60, 70), width=2); y += 14
            for label, text in entries:
                lines = wrap_px(d, f"{label} — {text}", ef, W)
                for li, line in enumerate(lines):
                    if li == 0:
                        lw = d.textlength(label + " — ", font=elf)
                        d.text((M, y), label + " — ", font=elf, fill=GOLD)
                        rest = line[len(label) + 3:] if line.startswith(label) else line
                        d.text((M + lw, y), rest, font=ef, fill=WHITE)
                    else:
                        d.text((M, y), line, font=ef, fill=WHITE)
                    y += lh
                y += 5
            return y + 8

        y = section("THE STORY", story, rule_y + 430)
        y = section("THE EVIDENCE", evidence, y)
        spaced_left(d, M, y, "STILL OPEN", F(BOLD, 30), GOLD, 9); y += 38
        d.line([M, y, 1080 - M, y], fill=(50, 60, 70), width=2); y += 14
        for q in openq:
            d.text((M, y), "?", font=F(BOLD, 32), fill=GOLD)
            for line in wrap_px(d, q, F(REG, 32), W - 52):
                d.text((M + 52, y), line, font=F(REG, 32), fill=WHITE); y += 38
            y += 3
        d.text((M, y + 8), honesty, font=F(OBL, 26), fill=MUTED); y += 52
        if y <= 1688:
            break
        print(f"  {name}: entry size {entry_size} ends y={y} — shrinking")
    d.line([M, 1692, 1080 - M, 1692], fill=(50, 60, 70), width=2)
    qr = Image.open(f"{REPO}/qr/{name}-qr.png").convert("RGB").resize((185, 185))
    fy = 1705
    img.paste(qr, (M, fy))
    d.text((M + 225, fy + 2), "Scan for the full", font=F(BOLD, 44), fill=WHITE)
    d.text((M + 225, fy + 56), "interactive brain — free", font=F(BOLD, 44), fill=WHITE)
    d.text((M + 225, fy + 118), "veritaso.github.io/mystery-brains", font=F(REG, 33), fill=BLUE)
    d.text((M + 225, fy + 158), "@nyx.casebrains", font=F(REG, 33), fill=MUTED)
    for out in (f"{REPO}/{name}-poster.png", f"{REPO}/posts/{name}-poster.png"):
        img.save(out); print("poster", out, os.path.getsize(out), "content ends y=", y)

HK_PAL = ["#e88ca0", "#d9c27a", "#d98a5e", "#7a6fd0", "#3fbfae", "#7fb0d9", "#b088d9"]
RO_PAL = ["#e88ca0", "#d9c27a", "#3fbfae", "#7fb0d9", "#7a6fd0", "#b088d9", "#d98a5e"]

if __name__ == "__main__":
    which = os.environ.get("ONLY", "covers")
    if which == "covers":
        cover("hinterkaifeck", "HINTERKAIFECK", "1922",
              ["Footprints came out of the forest", "to the farm. None ever went back."],
              "A brain of the public record — the six, the farm, the questions.",
              "70 MEMORIES · 113 CONNECTIONS · 7 RINGS", HK_PAL, 106)
        cover("roanoke", "ROANOKE", "1587",
              ["A whole colony vanished.", "One word was carved on a post."],
              "A brain of the public record — the voyages, the carving, the questions.",
              "72 MEMORIES · 118 CONNECTIONS · 7 RINGS", RO_PAL, 132)
        qr_card("hinterkaifeck"); qr_card("roanoke")
    elif which == "posters":
        hk_sphere = Image.open("/tmp/panels-work/hinterkaifeck-sphere.png").convert("RGBA")
        poster("hinterkaifeck", "HINTERKAIFECK", "1922",
               "Footprints came to the farm. None ever went back.",
               "71 points · 113 connections · 7 rings",
               [("WEEKS BEFORE", "Footsteps sound in the attic. A newspaper no one bought appears. A house key vanishes. Gruber tells the neighbours — and refuses their help."),
                ("29 MARCH 1922", "He finds footprints in fresh snow: one line from the forest to his house, and none going back."),
                ("31 MARCH 1922", "A new maid arrives for her first day. That night four of the family are killed in the barn, one by one; the maid and Josef in the house."),
                ("1–4 APRIL", "Smoke rises from the chimney. The animals are fed. For three days the farm looks alive — and no one is seen."),
                ("4 APRIL 1922", "Neighbours open the barn and find the six. A hundred people will be questioned. No one is ever charged.")],
               [("THE FOOTPRINTS", "One line of prints in the snow's brief lifetime. They prove a crossing — not who, and not when he left, if he left."),
                ("THE MATTOCK", "The weapon was the farm's own tool, left in the barn with the dead."),
                ("THE FED ANIMALS", "Cattle fed, bread eaten, a fire lit across three days — the strangest inference of all: the killer stayed.")],
               ["Who was in the attic — if anyone was?",
                "What can one-way footprints actually prove?",
                "Why stay three days on the farm you have just emptied?"],
               "The public record, organized — theories labeled as theories, no accusations.",
               hk_sphere, 104)
        ro_sphere = Image.open("/tmp/panels-work/roanoke-sphere.png").convert("RGBA")
        poster("roanoke", "ROANOKE", "1587",
               "115 people vanished. One word was carved on a post.",
               "73 points · 118 connections · 7 rings",
               [("JULY 1587", "About 115 English men, women and children are put ashore on Roanoke Island to plant the first English town in America."),
                ("18 AUGUST 1587", "Virginia Dare is born, the first English child born in the Americas. Nine days later the colonists send their governor home for relief."),
                ("1588–1590", "The Armada year closes the sea. For three years no ship gets back to Roanoke."),
                ("AUGUST 1590", "White returns. The town stands dismantled and empty — no graves, no cross of distress. On a post: CROATOAN."),
                ("SINCE 1590", "Searches then and excavations now have found traces, objects and theories — never a deciding fact.")],
               [("THE CARVING", "CROATOAN on the post, CRO on a tree — the agreed signal of a move to Manteo's island, if it was sent as agreed."),
                ("THE EMPTY TOWN", "Houses taken down, nothing burned, no bodies: the shape of a departure, not of a massacre."),
                ("THE PATCHED MAP", "A patch on White's own map hides a fort symbol fifty miles inland — where Elizabethan objects now surface at Site X.")],
               ["Did the colony reach Croatoan — and live on there?",
                "Did part of it move fifty miles inland, as the map hints?",
                "What single find would settle it?"],
               "The public record, organized — every theory labeled, every contest named.",
               ro_sphere, 120)
