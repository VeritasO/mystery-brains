from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFilter
import io
STUDY="/home/hatch/workspace/battle-training/study"
for name in ("hinterkaifeck","roanoke"):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
        pg.goto(f"file://{STUDY}/case-brain-{name}-20261128/{name}-brain.html")
        pg.wait_for_timeout(1000)
        pg.evaluate("() => { SG.drag={pid:-1,x:0,y:0}; SG.dist=660; }")
        pg.wait_for_timeout(400)
        shot = pg.locator("#scv").screenshot()
        b.close()
    img = Image.open(io.BytesIO(shot)).convert("RGB")
    w,h = img.size; s = int(min(w,h)*0.94)
    cx, cy = w//2, h//2
    img = img.crop((cx-s//2, cy-s//2, cx+s//2, cy+s//2)).resize((760,760))
    mask = Image.new("L",(760,760),0)
    md = ImageDraw.Draw(mask)
    md.ellipse([8,8,752,752], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(6))
    out = Image.new("RGBA",(760,760),(16,20,24,255))
    out.paste(img,(0,0),mask)
    out.save(f"/tmp/panels-work/{name}-sphere.png")
    print(name, "sphere saved", img.size)
