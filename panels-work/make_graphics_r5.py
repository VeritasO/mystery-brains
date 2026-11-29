#!/usr/bin/env python3
"""Round-5 designed graphics: covers, QR cards, posters for Gardner,
Villisca, and the Cooper + Zodiac redos. Reuses make_graphics.py's cover()
and qr_card() verbatim; poster2() is make_graphics.poster() with the footer
QR path parameterised (the launch brains' plain QRs are qr/qr-db-cooper.png
and qr/qr-zodiac.png, not qr/<name>-qr.png)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from make_graphics import (REPO, BG, GOLD, WHITE, MUTED, BLUE, F, BOLD, REG,
                           OBL, spaced, spaced_left, centred, wrap_px, cover,
                           qr_card)

PW = os.path.join(REPO, "panels-work")


def poster2(name, title, year, tagline, counts, story, evidence, openq,
            honesty, sphere_img, title_size, qr_path):
    M = 70
    W = 1080 - 2 * M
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
            d.line([M, y, 1080 - M, y], fill=(50, 60, 70), width=2)
            y += 14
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
        spaced_left(d, M, y, "STILL OPEN", F(BOLD, 30), GOLD, 9)
        y += 38
        d.line([M, y, 1080 - M, y], fill=(50, 60, 70), width=2)
        y += 14
        for q in openq:
            d.text((M, y), "?", font=F(BOLD, 32), fill=GOLD)
            for line in wrap_px(d, q, F(REG, 32), W - 52):
                d.text((M + 52, y), line, font=F(REG, 32), fill=WHITE)
                y += 38
            y += 3
        d.text((M, y + 8), honesty, font=F(OBL, 26), fill=MUTED)
        y += 52
        if y <= 1688:
            break
        print(f"  {name}: entry size {entry_size} ends y={y} — shrinking")
    d.line([M, 1692, 1080 - M, 1692], fill=(50, 60, 70), width=2)
    qr = Image.open(qr_path).convert("RGB").resize((185, 185))
    fy = 1705
    img.paste(qr, (M, fy))
    d.text((M + 225, fy + 2), "Scan for the full", font=F(BOLD, 44), fill=WHITE)
    d.text((M + 225, fy + 56), "interactive brain — free", font=F(BOLD, 44), fill=WHITE)
    d.text((M + 225, fy + 118), "veritaso.github.io/mystery-brains", font=F(REG, 33), fill=BLUE)
    d.text((M + 225, fy + 158), "@nyx.casebrains", font=F(REG, 33), fill=MUTED)
    for out in (f"{REPO}/{name}-poster.png", f"{REPO}/posts/{name}-poster.png"):
        img.save(out)
        print("poster", out, os.path.getsize(out), "content ends y=", y)


GA_PAL = ["#d9c27a", "#7fb0d9", "#e88ca0", "#3fbfae", "#b088d9", "#d98a5e", "#7a6fd0"]
VI_PAL = ["#e88ca0", "#d9c27a", "#d98a5e", "#7a6fd0", "#3fbfae", "#7fb0d9", "#b088d9"]
CO_PAL = ["#e8c15a", "#5aa2e8", "#4cc38a", "#d4a373", "#e88bb0", "#b388eb", "#6ee7c8"]
ZO_PAL = ["#e8c15a", "#5aa2e8", "#6ee7c8", "#4cc38a", "#e88bb0", "#d4a373", "#b388eb"]

if __name__ == "__main__":
    which = os.environ.get("ONLY", "covers")
    if which == "covers":
        cover("gardner", "THE GARDNER HEIST", "1990",
              ["Thirteen works of art walked out", "of a Boston museum. None came back."],
              "A brain of the public record — the museum, the night, the thirteen, the questions.",
              "71 MEMORIES · 117 CONNECTIONS · 7 RINGS", GA_PAL, 76)
        cover("villisca", "VILLISCA", "1912",
              ["Eight people went to sleep", "in one house. None of them woke."],
              "A brain of the public record — the people, the night, the candidacies, the questions.",
              "70 MEMORIES · 114 CONNECTIONS · 7 RINGS", VI_PAL, 120)
        cover("cooper", "D.B. COOPER", "1971",
              ["He jumped into the dark with $200,000.", "Only $5,800 ever surfaced."],
              "A brain of the public record — the night, the money, the men accused, the theories.",
              "70 MEMORIES · 120 CONNECTIONS · 7 RINGS", CO_PAL, 108)
        cover("zodiac", "ZODIAC", "1968–69",
              ["He wrote the letters. He set the ciphers.", "Nobody knows his name."],
              "A brain of the public record — the attacks, the letters, the evidence, the questions.",
              "76 MEMORIES · 120 CONNECTIONS · 7 RINGS", ZO_PAL, 132)
        for n in ("gardner", "villisca", "cooper", "zodiac"):
            qr_card(n)
    elif which == "posters":
        poster2("gardner", "THE GARDNER HEIST", "1990",
                "Thirteen works walked out. The frames still hang empty.",
                "72 points · 117 connections · 7 rings",
                [("1:24 A.M., 18 MARCH 1990", "Two men in police uniforms buzz the side door. The guard leaves the panic button and lets them in."),
                 ("THE NEXT 81 MINUTES", "Both guards are taped up in the basement. The men cut the Vermeer and Rembrandt from their frames."),
                 ("WHAT THEY TOOK", "Thirteen works: a Vermeer, three Rembrandts, a Manet, five Degas, a Flinck, a gu, an eagle — half a billion dollars."),
                 ("THE MORNING", "The day shift finds the desk empty, the guards bound below. The motion detectors hold the whole night."),
                 ("SINCE 1990", "The FBI says the thieves are identified and dead. The art has never surfaced. The reward: ten million.")],
                [("THE MOTION RECORD", "Every room logged — except one Blue Room passage the men must have made."),
                 ("THE FRAMES", "Left in an office, paintings cut free. They still hang empty in the Dutch Room, by the will."),
                 ("THE VIDEO", "2015: the FBI releases tape of an unknown man let in the night before. Never identified.")],
                ["Where are the thirteen works now?",
                 "Who were the two men — and who sent them?",
                 "Have the works survived thirty-five years?"],
                "The public record, organized — theories labeled as theories, no accusations.",
                Image.open(f"{PW}/gardner-sphere.png").convert("RGBA"), 76,
                f"{REPO}/qr/gardner-qr.png")
        poster2("villisca", "VILLISCA", "1912",
                "Eight people went to sleep in one house. None of them woke.",
                "71 points · 114 connections · 7 rings",
                [("SUNDAY, 9 JUNE 1912", "The Moores walk home from the Children's Day program with two guests — Ina and Lena Stillinger."),
                 ("THE NIGHT", "After midnight, someone takes the family's own axe from the yard and goes room to room. Eight die in their beds."),
                 ("THE FOUND STATE", "Faces covered. Mirrors draped. A lamp with its chimney off. Four pounds of bacon beside the axe."),
                 ("7 A.M., 10 JUNE", "Mary Peckham finds the house silent. Ross Moore opens it with his key — the town knows within the hour."),
                 ("AFTER", "A minister confesses, recants, is acquitted. One indictment in a decade of grand juries — no conviction.")],
                [("THE AXE", "Josiah Moore's own axe, wiped and left in the guest room. The weapon was the house's, and stayed."),
                 ("THE COVERINGS", "Faces, mirrors, glass — covered after death, by the investigation's reading. Unexplained still."),
                 ("THE TRAMPLED SCENE", "The town walked through before any perimeter held. The first morning's cost is unrecoverable.")],
                ["Who was in the house — one man, or more?",
                 "Did he wait in the attic?",
                 "How did no one wake?"],
                "The public record, organized — every candidacy labeled, every contest named.",
                Image.open(f"{PW}/villisca-sphere.png").convert("RGBA"), 120,
                f"{REPO}/qr/villisca-qr.png")
        poster2("cooper", "D.B. COOPER", "1971",
                "He jumped into the dark with $200,000. Only $5,800 ever surfaced.",
                "71 points · 120 connections · 7 rings",
                [("24 NOVEMBER 1971", "A quiet man in a suit flies to Seattle as Dan Cooper — and shows a briefcase he says is a bomb."),
                 ("THE DEMANDS", "$200,000 in twenties, four parachutes, a fuel truck in Seattle. Passengers freed; crew stays."),
                 ("8:13 P.M.", "Over southwest Washington, in rain and dark, the airstair lowers. He is gone. Reno: stair down, no one aboard."),
                 ("FEBRUARY 1980", "A boy on Tena Bar digs up three bundles of the ransom — $5,800, rotted but readable. The rest: never."),
                 ("2016", "After forty-five years the FBI stands down — the only unsolved air piracy in U.S. history.")],
                [("THE TIE", "A clip-on tie left on seat 18-E — DNA a frayed thread, particles rare titanium. The most handled clue."),
                 ("THE MONEY", "The Tena Bar bundles: strata say after 1974; diatoms say spring water. How they travelled is argued."),
                 ("THE DUMMY RESERVE", "Of four parachutes he took two — one a sewn-shut training dummy. Trained, or amateur? Both argued.")],
                ["Who was he?",
                 "Did he live or die that night?",
                 "Where is the other $194,200?"],
                "The public record, organized — theories labeled as theories, no accusations.",
                Image.open(f"{PW}/cooper-sphere.png").convert("RGBA"), 108,
                f"{REPO}/qr/qr-db-cooper.png")
        poster2("zodiac", "ZODIAC", "1968–69",
                "He wrote the letters. He set the ciphers. Nobody knows his name.",
                "77 points · 120 connections · 7 rings",
                [("DECEMBER 1968", "Two teenagers shot on Lake Herman Road. Six months on, a second couple attacked — and the killer phones it in."),
                 ("AUGUST 1969", "Three newspapers get one cipher in pieces — and a name: 'This is the Zodiac speaking.' Cracked in a week."),
                 ("AUTUMN 1969", "Berryessa: a costume, writing on the car door. San Francisco: a cab driver killed, his shirt mailed as proof."),
                 ("THE LETTERS RUN ON", "Ciphers, cards and taunts for five years — then silence. The Z13 and Z32 have never been solved."),
                 ("DECEMBER 2020", "A citizen team cracks the Z340 after fifty-one years — the great modern breakthrough. It names no one.")],
                [("THE SHIRT PIECES", "Paul Stine's shirt, mailed in three letters — the evidence tying the writer to the murders."),
                 ("THE 2002 DNA PROFILE", "A partial profile from the stamps — 'a machine for saying no.' It has matched no one."),
                 ("THE PRINTS", "Bloody prints in the cab, a wet palm print at Berryessa — lifted, kept, matched never.")],
                ["What is his name?",
                 "What do the Z13 and Z32 ciphers say?",
                 "Is the 2002 DNA profile even his?"],
                "The public record, organized — theories labeled as theories, no accusations.",
                Image.open(f"{PW}/zodiac-sphere.png").convert("RGBA"), 132,
                f"{REPO}/qr/qr-zodiac.png")
