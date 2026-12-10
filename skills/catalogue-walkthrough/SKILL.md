---
name: catalogue-walkthrough
description: Turn a dictated walk-through of a printed supplier catalogue (Uline, Grainger, McMaster, any meaty B2B catalogue) plus phone photos of its pages into structured notes - every item with page, SKU, price and what the reader said about it - rendered as a PDF. Transcription, vision on each photo, and an agent joining the two by page number and wall-clock time. Use on "I went through the catalogue and recorded notes", "turn my catalogue voice notes and photos into a document", "match my dictation to the page photos", "catalogue walkthrough".
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(uv *), Bash(ffmpeg *), Bash(ffprobe *), Bash(adb *), Bash(typst *), Bash(ls *), Bash(mkdir *), Bash(cp *)
---

# Catalogue walk-through

A printed B2B catalogue is the best map of what exists in a category: every permutation, side by
side, with SKUs and quantity-break prices. Reading one with a voice recorder running is fast; turning
the recording into something you can act on is the slow part. This skill does that part.

**Inputs**: voice notes made while reading (the reader says page numbers and SKUs as they go) and phone
photos of the pages they talked about. **Output**: `notes/items.yaml` (one record per item) and
`output/<catalogue>-notes.pdf`.

Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts/catalogue/` (each is a `uv run` script with inline dependencies).

## Workspace

One repo per catalogue reading, e.g. `<Supplier>-Catalogue-Notes-<YYYY-MM>`:

```
audio/          original recordings (filenames keep the recorder's start time)
transcripts/    <recording>.md, paragraphs prefixed [MM:SS]
photos/         page photos (filenames keep the camera's timestamp)
vision/         one JSON per photo, from vision.py
notes/          timeline.json, items.yaml, picks-*.md
output/         the PDF
```

**Copyright.** Prices, SKUs, specs and page numbers are facts; the page photos reproduce the supplier's
photography and layout. Keep photos in a private repo. A public repo gets the facts, the reader's
commentary and at most one or two cropped demo photos, captioned with the source.

## Steps

1. **Collect.** Pull recordings and photos keeping original filenames: the start time in the recording
   name and the capture time in the photo name are what join them. From an Android phone over ADB, list by
   date first and confirm with the user which recordings belong to the session. Photos taken the same day
   often include unrelated shots (people, rooms); vision flags them, and they stay out of any repo.
2. **Transcribe** with timestamps that match the real audio. Check: the last timestamp must be close to the
   file's duration (`ffprobe`). On 2026-12-10 a Gemini Flash transcript of a 25:07 recording ended at
   [34:30], so its times were useless for alignment. A Whisper-family ASR with segment timestamps was
   accurate and also got proper names right where Gemini did not. `transcribe.py` (Gemini) is the
   fallback, fine for text, not for timing.
3. **Read the photos**: `uv run vision.py vision/ photos/*.jpg --catalogue "<Supplier>"`. Resumable.
   About $0.001 per photo on Gemini Flash (2026-12-10). Check a few by eye: vision drops page numbers
   when the photo crops the footer, and occasionally misreads a digit in a SKU.
4. **Align**: `uv run align.py --audio transcripts/ --photos photos/ --vision vision/ > notes/timeline.json`.
   The join, in order of trust:
   - **Page number** spoken in the transcript and printed on the photo (strongest).
   - **SKU** spoken and printed.
   - **Wall-clock time**, when photos were taken during the recording (`nearby` segments).
   Readers often photograph afterwards, from a list of pages they mentioned; then time is no help and page
   and SKU carry the join.
5. **Write `notes/items.yaml`**, one record per item the reader commented on:
   ```yaml
   - page: 22
     section: Carts / Mobile work centers
     item: Mobile work center
     skus: [H-1234]           # as printed; mark inferred ones `# inferred`
     price: "$515"
     said: "This would be the dream ... for the book inventory"   # reader's words, trimmed
     verdict: want | maybe | interesting | ruled-out
     for: [self]              # people or projects the reader tied it to
     photos: [IMG20261210162902.jpg]
     sources: [transcript 14_55_01 @14:52, photo]
   ```
   Separate what the transcript says from what the photo shows from what you inferred. ASR mangles SKUs
   and numbers ("8591" for H-591): the photo wins when they disagree, and an unmatched SKU is flagged, not
   guessed. Record items the reader ruled out, with why: "not this" is useful later.
6. **Enrich (optional).** If the supplier has an online catalogue or product pages, add the online page
   or product URL and the current price. Cite links; don't copy page images.
7. **Render** the PDF with Typst: a contents page by section, then one block per item (photo
   thumbnail, page, SKU, price, the reader's comment), then an index by SKU and by person/project.
   Template: `${CLAUDE_PLUGIN_ROOT}/template/catalogue-walkthrough/notes.typ`.
8. **Picks**: hand off to `catalogue-picks` for per-person or per-project lists.

## Handoffs

- An item worth buying → `spec-as-code` or `bom-build`; a supplier with no local presence →
  `part-number-equivalence` and `vendor-identification` to find who sells the same thing locally.
