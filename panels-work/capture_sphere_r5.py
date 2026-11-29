"""Round-5 sphere captures (Gardner, Villisca, Cooper redo, Zodiac redo) —
same method as capture_sphere.py: live canvas capture of the study brain,
circular-cropped to 760x760 RGBA, saved into panels-work/."""
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFilter
import io, os

STUDY = "/home/hatch/workspace/battle-training/study"
OUT = "/home/hatch/workspace/mystery-brains/panels-work"
BRAINS = {
    "gardner": "case-brain-gardner-20261128/gardner-brain.html",
    "villisca": "case-brain-villisca-20261128/villisca-brain.html",
    "cooper": "case-brain-cooper-20261128/db-cooper-brain.html",
    "zodiac": "case-brain-zodiac-20261128/zodiac-brain.html",
}
for name, rel in BRAINS.items():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto(f"file://{STUDY}/{rel}")
        pg.wait_for_timeout(1000)
        pg.evaluate("() => { SG.drag={pid:-1,x:0,y:0}; SG.dist=660; }")
        pg.wait_for_timeout(400)
        shot = pg.locator("#scv").screenshot()
        b.close()
    img = Image.open(io.BytesIO(shot)).convert("RGB")
    w, h = img.size
    s = int(min(w, h) * 0.94)
    cx, cy = w // 2, h // 2
    img = img.crop((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2)).resize((760, 760))
    mask = Image.new("L", (760, 760), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([8, 8, 752, 752], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(6))
    out = Image.new("RGBA", (760, 760), (16, 20, 24, 255))
    out.paste(img, (0, 0), mask)
    path = os.path.join(OUT, f"{name}-sphere.png")
    out.save(path)
    print(name, "sphere saved", path, os.path.getsize(path))
