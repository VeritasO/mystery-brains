#!/usr/bin/env python3
"""Capture the 20-panel carousel sets for Hinterkaifeck + Roanoke,
following the established shot list (see posts/dyatlov-panels/PANELS.md):
Playwright + Chromium headless, viewport 1080x1350, driving the app's own
controls (filter chips, selectPoint(), SG rotation/zoom parameters).
Panels 02-19 are unedited screenshots of the STUDY brain file (the web
edition adds only a fixed footer strip). Panels 01 + 20 are designed cards.
"""
import json, math, os, sys
from playwright.sync_api import sync_playwright

STUDY = "/home/hatch/workspace/battle-training/study"
REPO = "/home/hatch/workspace/mystery-brains"

BRAINS = {
    "hinterkaifeck": {
        "rings": ["the-people", "the-farm", "the-days-before", "the-night",
                  "the-discovery", "the-investigation", "the-open-questions"],
        "featured": ["d-footprints", "d-attic-noises", "n-the-barn",
                     "f-animals", "i-stay", "n-silence"],
        "conn": "d-footprints",
        "questions": "q-questions",
    },
    "roanoke": {
        "rings": ["the-people", "the-voyages", "the-colony", "the-parting",
                  "the-return", "theories", "the-open-questions"],
        "featured": ["r-post", "c-birth", "p-agreement", "r-dismantled",
                     "th-croatoan", "q-unknown"],
        "conn": "r-post",
        "questions": "th-questions",
    },
}


def frame_top(pg):
    pg.evaluate("""() => { const el = document.getElementById('fBar');
      window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY); }""")


def frame_detail(pg):
    pg.evaluate("""() => { const el = document.getElementById('sDetail');
      window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 400); }""")


def freeze(pg):
    pg.evaluate("() => { SG.drag = {pid: -1, x: 0, y: 0}; }")


def reset(pg):
    pg.click("#fReset")
    pg.wait_for_timeout(300)


def shoot(pg, out):
    pg.wait_for_timeout(250)
    pg.screenshot(path=out)
    print("  shot", out)


def capture(pg, name, cfg):
    src = f"{STUDY}/case-brain-{name}-20261128/{name}-brain.html"
    outdir = f"{REPO}/posts/{name}-panels"
    os.makedirs(outdir, exist_ok=True)
    pg.goto("file://" + src)
    pg.wait_for_timeout(1000)
    freeze(pg)
    # rotation freeze check
    r1 = pg.evaluate("() => SG.rotY")
    pg.wait_for_timeout(500)
    r2 = pg.evaluate("() => SG.rotY")
    print(f"  rotY freeze: {r1} -> {r2} ({'FROZEN' if r1 == r2 else 'DRIFTING'})")

    audit = {}

    # 03 first (pristine initial load state, default view) — shoot before
    # any interaction beyond the freeze (freeze only stops rotation drift).
    frame_top(pg)
    audit["fcount_03"] = pg.evaluate("() => document.getElementById('fCount').textContent")
    shoot(pg, f"{outdir}/03.png")

    # 02 — whole sphere, zoomed (dist 660), reset state, preamble below
    reset(pg)
    pg.evaluate("() => { SG.dist = 660; }")
    frame_top(pg)
    audit["fcount_02"] = pg.evaluate("() => document.getElementById('fCount').textContent")
    shoot(pg, f"{outdir}/02.png")

    # 04 — centre point open
    reset(pg)
    pg.evaluate("() => selectPoint('core')")
    pg.wait_for_timeout(300)
    frame_detail(pg)
    shoot(pg, f"{outdir}/04.png")

    # 05-11 — ring views via the app's own filter chips
    for i, ring in enumerate(cfg["rings"]):
        reset(pg)
        pg.click(f'.fchip[data-ring="{ring}"]')
        pg.wait_for_timeout(300)
        frame_top(pg)
        audit[f"fcount_ring_{ring}"] = pg.evaluate(
            "() => document.getElementById('fCount').textContent")
        shoot(pg, f"{outdir}/{5 + i:02d}.png")

    # 12-17 — featured points, faced front, detail framing
    for i, pid in enumerate(cfg["featured"]):
        reset(pg)
        pos = pg.evaluate(f"() => SG.byId['{pid}'].pos")
        rot_y = math.atan2(-pos[0], -pos[2])
        pg.evaluate(f"() => {{ selectPoint('{pid}'); SG.rotY = {rot_y}; }}")
        pg.wait_for_timeout(300)
        frame_detail(pg)
        shoot(pg, f"{outdir}/{12 + i:02d}.png")
        audit[f"pos_{pid}"] = pos

    # 18 — connections view, sphere framing, dist 700
    reset(pg)
    pid = cfg["conn"]
    pos = pg.evaluate(f"() => SG.byId['{pid}'].pos")
    rot_y = math.atan2(-pos[0], -pos[2])
    pg.evaluate(f"() => {{ selectPoint('{pid}'); SG.rotY = {rot_y}; SG.dist = 700; }}")
    pg.wait_for_timeout(300)
    frame_top(pg)
    shoot(pg, f"{outdir}/18.png")
    audit[f"pos_{pid}"] = pos

    # 19 — still open: the 'what any answer must answer' point, card open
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
    json.dump(audits, open("/tmp/panels-work/capture-audit.json", "w"), indent=1)


if __name__ == "__main__":
    main()
