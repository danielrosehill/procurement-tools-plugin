# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""Put transcript paragraphs and photos on one wall-clock timeline.

Usage: uv run align.py --audio DIR --photos DIR --vision DIR [--window 90] > timeline.json

Recording start time: from the filename (ASR Voice Recorder `YYYY_MM_DD_HH_MM_SS`, or any
name containing YYYYMMDD[_-]HHMMSS), else the file's mtime minus nothing (warns). Photo time:
filename (`IMGYYYYMMDDHHMMSS`, `PXL_YYYYMMDD_HHMMSS`, `YYYYMMDD_HHMMSS`), else EXIF
DateTimeOriginal. Both are the phone's local clock, so they compare directly.

Output: {"segments": [{"t", "recording", "offset", "text"}],
         "photos": [{"t", "file", "vision": {...}, "nearby": [segment indexes within ±window s]}]}
Photos taken while no recording was running get the nearest segments by distance instead.
"""
import argparse, datetime as dt, json, pathlib, re, sys

from PIL import Image

PAT = re.compile(r"(20\d\d)[_-]?(\d\d)[_-]?(\d\d)[_-]?(\d\d)[_-]?(\d\d)[_-]?(\d\d)")
SEG = re.compile(r"\[(\d+):(\d\d)(?::(\d\d))?\]")


def stamp(p: pathlib.Path) -> dt.datetime | None:
    m = PAT.search(p.stem)
    if m:
        return dt.datetime(*map(int, m.groups()))
    try:
        v = Image.open(p).getexif().get_ifd(0x8769).get(36867)
        return dt.datetime.strptime(v, "%Y:%m:%d %H:%M:%S") if v else None
    except Exception:
        return None


def segments(txt: pathlib.Path, start: dt.datetime) -> list[dict]:
    body = txt.read_text()
    marks = list(SEG.finditer(body))
    out = []
    for i, m in enumerate(marks):
        a, b, c = m.groups()
        off = int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
        text = body[m.end(): marks[i + 1].start() if i + 1 < len(marks) else len(body)].strip()
        out.append({"t": (start + dt.timedelta(seconds=off)).isoformat(), "recording": txt.stem,
                    "offset": f"{off // 60:02d}:{off % 60:02d}", "text": text})
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--vision", required=True)
    ap.add_argument("--window", type=int, default=90)
    a = ap.parse_args()
    segs = []
    for txt in sorted([*pathlib.Path(a.audio).glob("*.txt"), *pathlib.Path(a.audio).glob("*.md")]):
        start = stamp(txt)
        if not start:
            print(f"warn: no start time in {txt.name}, skipped", file=sys.stderr)
            continue
        segs += segments(txt, start)
    segs.sort(key=lambda s: s["t"])
    ts = [dt.datetime.fromisoformat(s["t"]) for s in segs]
    photos = []
    for p in sorted(pathlib.Path(a.photos).glob("*")):
        if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".heic", ".webp"}:
            continue
        t = stamp(p)
        v = pathlib.Path(a.vision) / f"{p.stem}.json"
        vision = json.loads(v.read_text()) if v.exists() else None
        near = []
        if t and ts:
            near = [i for i, x in enumerate(ts) if abs((x - t).total_seconds()) <= a.window]
            if not near:
                near = sorted(range(len(ts)), key=lambda i: abs((ts[i] - t).total_seconds()))[:2]
        photos.append({"t": t.isoformat() if t else None, "file": p.name, "vision": vision, "nearby": near})
    json.dump({"segments": segs, "photos": photos}, sys.stdout, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
