#!/usr/bin/env python3
"""Annotate mockup images with callout labels and dimension lines, and build an A4 PDF.

Usage: uv run --with pillow python -I annotate_mockups.py annotations.json SRC_DIR OUT_DIR
annotations.json:
{
  "title": "page title (any language)", "rtl": true,
  "footer": ["requirement line", "..."], "disclaimer": "Illustrative render, not to scale",
  "pdf_name": "what-we-need.pdf",
  "images": {
    "02-open": {
      "caption": "Doors open: shelves with bins",
      "labels": [{"point": [720, 262], "box": [745, 120], "main": "ארקלית מס׳ 3", "sub": "Arkalit No. 3"}],
      "dims":   [{"x": 70, "y0": 182, "y1": 870, "box": [10, 620], "main": "גובה כולל ≈105 ס״מ", "sub": "Overall ≈105 cm"}]
    }
  }
}
Coordinates are pixels in the source image (nano-banana: 1024x1024). Look at each render first.
Hebrew/Arabic: Pillow built with libraqm shapes RTL itself. Do NOT pre-apply python-bidi
get_display, or the text comes out reversed (seen 2026-12-14). Check one output image.
Font: DejaVu Sans (has Hebrew); override with env MOCKUP_FONT / MOCKUP_FONT_BOLD.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
cfg = json.load(open(sys.argv[1])); src, out = sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
FB = os.environ.get("MOCKUP_FONT_BOLD", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
FR = os.environ.get("MOCKUP_FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
F = lambda s: ImageFont.truetype(FB, s); R = lambda s: ImageFont.truetype(FR, s)
RED = (200, 30, 30); rtl = cfg.get("rtl", False)

def box(d, x, y, main, sub, W):
    f1, f2 = F(28), R(21)
    w = max(d.textlength(main, font=f1), d.textlength(sub or "", font=f2)) + 24; h = 72 if sub else 44
    x = max(4, min(x, W - w - 4))
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill="white", outline=RED, width=3)
    tx, anc = (x + w - 12, "ra") if rtl else (x + 12, "la")
    d.text((tx, y + 6), main, font=f1, fill=(20, 20, 20), anchor=anc)
    if sub: d.text((tx, y + 42), sub, font=f2, fill=(80, 80, 80), anchor=anc)
    return x + w / 2, y + h / 2

for name, spec in cfg["images"].items():
    im = Image.open(f"{src}/{name}.png").convert("RGB"); d = ImageDraw.Draw(im); W = im.width
    for l in spec.get("labels", []):
        cx, cy = box(d, *l["box"], l["main"], l.get("sub"), W)
        (px, py) = l["point"]
        d.line([(cx, cy), (px, py)], fill=RED, width=4); d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED)
        box(d, *l["box"], l["main"], l.get("sub"), W)  # redraw box over the line
    for m in spec.get("dims", []):
        x, y0, y1 = m["x"], m["y0"], m["y1"]
        d.line([(x, y0), (x, y1)], fill=RED, width=4)
        for y in (y0, y1): d.line([(x - 14, y), (x + 14, y)], fill=RED, width=4)
        box(d, *m["box"], m["main"], m.get("sub"), W)
    im.save(f"{out}/{name}-annotated.png")

PW, PH, M = 1240, 1754, 80  # A4 at 150 dpi
pages, n = [], len(cfg["images"])
for i, (name, spec) in enumerate(cfg["images"].items()):
    p = Image.new("RGB", (PW, PH), "white"); d = ImageDraw.Draw(p)
    tx, anc = (PW - M, "ra") if rtl else (M, "la")
    d.text((tx, 80), cfg.get("title", ""), font=F(40), fill=(20, 20, 20), anchor=anc)
    d.text((tx, 140), f"{i+1}/{n} – {spec.get('caption','')}", font=R(32), fill=(60, 60, 60), anchor=anc)
    p.paste(Image.open(f"{out}/{name}-annotated.png").resize((1080, 1080)), (M, 210))
    y = 1340
    for line in cfg.get("footer", []):
        d.text((tx, y), line, font=R(30), fill=(30, 30, 30), anchor=anc); y += 52
    if cfg.get("disclaimer"): d.text((tx, y), cfg["disclaimer"], font=R(24), fill=(120, 120, 120), anchor=anc)
    pages.append(p)
pdf = f"{out}/{cfg.get('pdf_name', 'mockups.pdf')}"
pages[0].save(pdf, save_all=True, append_images=pages[1:], resolution=150)
print(pdf)
