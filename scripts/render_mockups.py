#!/usr/bin/env python3
"""Render product mockups for suppliers with fal.ai nano-banana (Gemini image).

Usage: FAL_KEY=... python3 -I render_mockups.py prompts.json OUT_DIR [--model fal-ai/nano-banana]
prompts.json: {"base": "shared description", "views": {"01-closed": "view-specific text", ...}}
Each view prompt = base + " " + view text, unless the view text starts with "!" (used as is).
Writes OUT_DIR/<view>.png and OUT_DIR/prompts.md. About $0.04 per image (2026-12).
"""
import json, os, sys, urllib.request, concurrent.futures as cf
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
model = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "fal-ai/nano-banana"
os.makedirs(out, exist_ok=True)
base = cfg.get("base", "")
P = {k: (v[1:] if v.startswith("!") else f"{base} {v}").strip() for k, v in cfg["views"].items()}
key = os.environ["FAL_KEY"]

def run(name):
    body = json.dumps({"prompt": P[name], "num_images": 1, "output_format": "png"}).encode()
    req = urllib.request.Request(f"https://fal.run/{model}", data=body,
                                 headers={"Authorization": "Key " + key, "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=240))
    urllib.request.urlretrieve(r["images"][0]["url"], f"{out}/{name}.png")
    return name

with cf.ThreadPoolExecutor(4) as ex:
    for f in cf.as_completed([ex.submit(run, n) for n in P]):
        try: print("ok", f.result())
        except Exception as e: print("ERR", e)
with open(f"{out}/prompts.md", "w") as fh:
    fh.write(f"# Mockup prompts ({model})\n\nIllustrative only, not to scale.\n\n")
    fh.write("\n\n".join(f"## {k}\n\n{v}" for k, v in P.items()) + "\n")
