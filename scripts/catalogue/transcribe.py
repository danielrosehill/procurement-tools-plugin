# /// script
# requires-python = ">=3.11"
# dependencies = ["google-genai"]
# ///
"""Transcribe catalogue walk-through voice notes with paragraph timestamps.

Usage: uv run transcribe.py [--model M] [--catalogue "Uline"] AUDIO [AUDIO ...]

Writes <audio>.txt beside each file, paragraphs prefixed [MM:SS] (offset into the
recording), which align.py turns into wall-clock times. Skips files whose .txt exists.
Key: GEMINI_API_KEY or GOOGLE_API_KEY. Uses the Gemini Files API, so hour-long files work.
Gemini reads wav/mp3/ogg/flac/aac; convert .opus first:
  ffmpeg -i in.opus -ac 1 -codec:a libmp3lame -b:a 48k in.mp3
Cost (2026-12-10, gemini-3.8-flash): ~32 tokens per second of audio, about $0.10 for 85 min.
"""
import argparse, os, pathlib, sys, time

from google import genai

PROMPT = (
    "Transcribe this voice note verbatim in English. The speaker is reviewing a printed {cat} catalogue: "
    "expect product names, model/SKU numbers, prices and page numbers; keep those exactly as spoken. "
    "Insert a timestamp marker [MM:SS] at the start of each paragraph, at least once a minute. "
    "Output only the transcript."
)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("audio", nargs="+")
    ap.add_argument("--model", default="gemini-3.8-flash")
    ap.add_argument("--catalogue", default="supplier")
    a = ap.parse_args()
    c = genai.Client(api_key=os.environ.get("GEMINI_API_KEY") or os.environ["GOOGLE_API_KEY"])
    for p in map(pathlib.Path, a.audio):
        out = p.with_suffix(".txt")
        if out.exists():
            continue
        f = c.files.upload(file=str(p))
        while f.state.name == "PROCESSING":
            time.sleep(3)
            f = c.files.get(name=f.name)
        r = c.models.generate_content(model=a.model, contents=[f, PROMPT.format(cat=a.catalogue)])
        out.write_text(r.text)
        u = r.usage_metadata
        print(f"{p.name}\tin={u.prompt_token_count}\tout={u.candidates_token_count}", file=sys.stderr, flush=True)
        c.files.delete(name=f.name)


if __name__ == "__main__":
    main()
