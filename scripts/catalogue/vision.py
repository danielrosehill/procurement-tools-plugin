# /// script
# requires-python = ">=3.11"
# dependencies = ["google-genai", "pillow"]
# ///
"""Read phone photos of catalogue pages into one JSON file per photo.

Usage: uv run vision.py [--model M] [--catalogue "Uline"] OUT_DIR PHOTO [PHOTO ...]

Each OUT_DIR/<photo-stem>.json holds is_catalogue_page, page_numbers, section, and
products[{name, model_numbers, key_specs, price_examples}], notes. Non-catalogue photos
(the room, the product in situ) come back with is_catalogue_page=false; keep them, they
often show what the speaker was talking about. Photos are EXIF-rotated and shrunk to
2000 px before sending. Skips photos already done, so it can be re-run after a failure.
Cost (2026-12-10, gemini-3.8-flash): ~1,200 tokens in and ~150 out per photo, about $0.20 for 200.
"""
import argparse, io, os, pathlib, sys

from google import genai
from google.genai import types
from PIL import Image, ImageOps

PROMPT = """This is a phone photo, probably of a page (or spread) of the printed {cat} catalogue. Return JSON only:
{{"is_catalogue_page": bool, "page_numbers": [int], "section": str, "products": [{{"name": str,
"model_numbers": [str], "key_specs": str, "price_examples": str}}], "notes": str}}
price_examples: a short summary such as "S-11271 $35 ea (1), $32 (2+)". Keep model numbers exactly as printed.
List every product family visible. If text is unreadable or cropped, say so in notes rather than guessing.
If it is not a catalogue page, describe what it shows in notes."""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir")
    ap.add_argument("photos", nargs="+")
    ap.add_argument("--model", default="gemini-3.8-flash")
    ap.add_argument("--catalogue", default="supplier")
    a = ap.parse_args()
    c = genai.Client(api_key=os.environ.get("GEMINI_API_KEY") or os.environ["GOOGLE_API_KEY"])
    out = pathlib.Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    tin = tout = n = 0
    for p in map(pathlib.Path, a.photos):
        o = out / f"{p.stem}.json"
        if o.exists():
            continue
        im = ImageOps.exif_transpose(Image.open(p))
        im.thumbnail((2000, 2000))
        b = io.BytesIO()
        im.convert("RGB").save(b, "JPEG", quality=85)
        r = c.models.generate_content(
            model=a.model,
            contents=[types.Part.from_bytes(data=b.getvalue(), mime_type="image/jpeg"), PROMPT.format(cat=a.catalogue)],
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
        o.write_text(r.text)
        n += 1
        tin += r.usage_metadata.prompt_token_count
        tout += r.usage_metadata.candidates_token_count or 0
    print(f"photos={n}\ttokens_in={tin}\ttokens_out={tout}", file=sys.stderr)


if __name__ == "__main__":
    main()
