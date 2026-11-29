#!/usr/bin/env python3
"""Round-5 panel captures (Gardner, Villisca, Cooper redo, Zodiac redo) —
the established shot list from capture_panels.py / posts/dyatlov-panels/
PANELS.md: Playwright + Chromium headless, viewport 1080x1350, driving the
app's own controls. Panels 02-19 are unedited screenshots of the STUDY
brain file (the web edition adds only a fixed footer strip). Panels 01
and 20 are the designed cards from make_graphics_r5.py."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capture_panels import frame_top, frame_detail, freeze, reset, shoot
from playwright.sync_api import sync_playwright

STUDY = "/home/hatch/workspace/battle-training/study"
REPO = "/home/hatch/workspace/mystery-brains"

BRAINS = {
    "gardner": {
        "src": "case-brain-gardner-20261128/gardner-brain.html",
        "rings": ["the-museum", "the-night", "the-thirteen", "the-hunt",
                  "theories", "the-empty-frames", "the-open-questions"],
        "featured": ["n-buzzer", "n-cutting", "t-concert", "t-storm",
                     "h-announcement2013", "e-frames"],
        "conn": "t-concert",
        "questions": "th-questions",
    },
    "villisca": {
        "src": "case-brain-villisca-20261128/villisca-brain.html",
        "rings": ["the-people", "the-town", "the-evening", "the-night",
                  "the-discovery", "the-candidacies", "the-open-questions"],
        "featured": ["e-childrens-day", "e-axe", "n-coverings", "n-bacon",
                     "d-horton", "c-kelly"],
        "conn": "n-coverings",
        "questions": "q-answer",
    },
    "cooper": {
        "src": "case-brain-cooper-20261128/db-cooper-brain.html",
        "rings": ["timeline", "the-man", "evidence", "the-money",
                  "suspects", "theories", "the-search"],
        "featured": ["t-jump", "m-name", "e-tie", "mo-tena", "s-weber",
                     "th-died"],
        "conn": "mo-tena",
        "questions": "th-unknowns",
    },
    "zodiac": {
        "src": "case-brain-zodiac-20261128/zodiac-brain.html",
        "rings": ["attacks", "letters", "the-man", "evidence", "suspects",
                  "investigation", "theories"],
        "featured": ["a-berryessa", "a-car-door", "l-z340-solved",
                     "m-sketch", "e-dna-2002", "s-allen"],
        "conn": "l-stine-letter",
        "questions": "t-unknown",
    },
}


def capture(pg, name, cfg):
    src = f"{STUDY}/{cfg['src']}"
    outdir = f"{REPO}/posts/{name}-panels"
    os.makedirs(outdir, exist_ok=True)
    pg.goto("file://" + src)
    pg.wait_for_timeout(1000)
    freeze(pg)
    r1 = pg.evaluate("() => SG.rotY")
    pg.wait_for_timeout(500)
    r2 = pg.evaluate("() => SG.rotY")
    print(f"  rotY freeze: {r1} -> {r2} ({'FROZEN' if r1 == r2 else 'DRIFTING'})")

    audit = {}
    frame_top(pg)
    audit["fcount_03"] = pg.evaluate("() => document.getElementById('fCount').textContent")
    shoot(pg, f"{outdir}/03.png")

    reset(pg)
    pg.evaluate("() => { SG.dist = 660; }")
    frame_top(pg)
    audit["fcount_02"] = pg.evaluate("() => document.getElementById('fCount').textContent")
    audit["legend_02"] = pg.evaluate(
        "() => { const el=[...document.querySelectorAll('*')].find(e=>e.children.length===0 && /points that matter/.test(e.textContent||'')); return el ? el.textContent : null; }")
    shoot(pg, f"{outdir}/02.png")

    reset(pg)
    pg.evaluate("() => selectPoint('core')")
    pg.wait_for_timeout(300)
    frame_detail(pg)
    shoot(pg, f"{outdir}/04.png")

    for i, ring in enumerate(cfg["rings"]):
        reset(pg)
        pg.click(f'.fchip[data-ring="{ring}"]')
        pg.wait_for_timeout(300)
        frame_top(pg)
        audit[f"fcount_ring_{ring}"] = pg.evaluate(
            "() => document.getElementById('fCount').textContent")
        shoot(pg, f"{outdir}/{5 + i:02d}.png")

    for i, pid in enumerate(cfg["featured"]):
        reset(pg)
        pos = pg.evaluate(f"() => SG.byId['{pid}'].pos")
        rot_y = math.atan2(-pos[0], -pos[2])
        pg.evaluate(f"() => {{ selectPoint('{pid}'); SG.rotY = {rot_y}; }}")
        pg.wait_for_timeout(300)
        frame_detail(pg)
        shoot(pg, f"{outdir}/{12 + i:02d}.png")
        audit[f"pos_{pid}"] = pos

    reset(pg)
    pid = cfg["conn"]
    pos = pg.evaluate(f"() => SG.byId['{pid}'].pos")
    rot_y = math.atan2(-pos[0], -pos[2])
    pg.evaluate(f"() => {{ selectPoint('{pid}'); SG.rotY = {rot_y}; SG.dist = 700; }}")
    pg.wait_for_timeout(300)
    frame_top(pg)
    shoot(pg, f"{outdir}/18.png")
    audit[f"pos_{pid}"] = pos
    audit["conn_count"] = pg.evaluate(f"() => SG.byId['{pid}'].links ? SG.byId['{pid}'].links.length : null")

    reset(pg)
    pg.evaluate(f"() => selectPoint('{cfg['questions']}')")
    pg.wait_for_timeout(300)
    frame_detail(pg)
    shoot(pg, f"{outdir}/19.png")

    print(f"  audit {name}: {json.dumps(audit)}")
    return audit


def main():
    audits = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name, cfg in BRAINS.items():
            print("capturing", name)
            audits[name] = capture(pg, name, cfg)
        b.close()
    json.dump(audits, open(os.path.join(REPO, "panels-work",
                                        "capture-audit-r5.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
