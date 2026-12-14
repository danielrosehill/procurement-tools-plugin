---
name: render-mockups
description: Render what you are trying to buy (AI product mockups), label it with the dimensions and parts that matter, and turn it into a one-file PDF for suppliers; then reverse-image-search the render to find real products that look like it. Use when a want is hard to describe in words or uncommon ("nobody seems to sell this"), before or during an RFQ round, or when sellers keep quoting the wrong thing. Triggers: "render what we want", "make a mockup to show suppliers", "draw it for them", "show them a picture".
allowed-tools: Read, Write, Edit, Bash(uv run *), Bash(python3 *), Bash(pdftoppm *)
---

# Render mockups for suppliers

A render shows sellers the shape of the thing in one glance, in any language. It works
well for uncommon combinations (e.g. a lockable mobile steel cabinet with shelves sized
for picking bins, which no one listed as such). Proven 2026-12-14: four renders, labelled
in Hebrew and English, went to 22 Israeli suppliers as a PDF; the same render through
Google Lens surfaced the trade name and local sellers (see step 6).

Cost: fal.ai `fal-ai/nano-banana` (Gemini 2.5 Flash Image), about $0.04 per image, so a
4-view set is about $0.16. Needs `FAL_KEY`.

## 1. Write the prompt file

Start from `examples/arkalit-cabinet.prompts.json`. Shape: one `base` paragraph shared by
every view (object, material, colour, approximate size, the features that must show), and
`views` that each add one camera position or state. Recipe that worked:

- Base: "Clean realistic product photo, studio lighting, light grey background, no text,
  no logos, no people." + the object + key features named concretely (e.g. "four swivel
  castors, two with red brake pedals", "keyed cylinder lock and padlock hasp").
- Views, 3-4 of them: **closed** (exterior features), **open with the real contents**
  (describe the contents physically: "open-front stackable plastic picking bins, sloped
  front, label holder"), **close-up** of the critical fit (start the text with `!` to
  drop the base), and **one alternative** configuration you would also accept.
- No text in the image: the model misspells it. Labels go on in step 3.

## 2. Render and look at every image

```
FAL_KEY=... python3 -I scripts/render_mockups.py prompts.json <spec-dir>/mockups
```

Open each PNG and check it against the spec: count of shelves, brakes visible, contents
plausible. Re-run only the views that missed, with the prompt tightened. Don't show the
user a set you haven't looked at. Save into the spec folder (`mockups/`), with
`prompts.md` (written by the script) so the set can be redone.

## 3. Label and dimension

Write `annotations.json` (example: `examples/arkalit-cabinet.annotations.json`): callout
labels (`point` on the feature, `box` where the label sits), dimension lines (`dims`),
a title, footer lines with the hard requirements, and a "not to scale" disclaimer.
Labels: local language on top, English below. Coordinates are image pixels, so read them
off each render.

Include the numbers sellers need to quote: internal depth, clear height per shelf,
overall height. Compute overall height from the contents (item height + ~2.5-3 cm
clearance per tier, + ~2 cm per shelf, + castor height ~15 cm) and say "≈" on the label.

```
uv run --with pillow python -I scripts/annotate_mockups.py annotations.json <mockups> <mockups>/annotated
```

Hebrew: Pillow's raqm layout shapes RTL itself; do **not** run `python-bidi` on the
strings or they print reversed. Render page 1 of the PDF (`pdftoppm -r 50 -png`) and look
at it before sending.

## 4. Send

Attach the PDF to the RFQ (`written-rfq`, `contact-sellers`). Hebrew or other RTL mail: HTML body with `dir="rtl"` on every block and a signature in the same language, never plain text; read the first sent message back before sending the rest of a batch. Attach as a follow-up in the
existing thread when a round is already open. Stage it for a URL first if the mail tool
needs one. Log the send with the quote log as usual. Say in the email that the image is
illustrative and any of their products that fit the use is welcome.

## 5. Keep it with the spec

Commit `mockups/` (renders, `prompts.md`, `annotations.json`, `annotated/`) next to the spec,
and note in the spec which version went to whom.

## 6. Then reverse-search the render

Run `reverse-image-search` on the clean (unlabelled) render, in the mode **From a render**.
The engine has never seen the render, so every hit is a real product that looks like what
you want: it gives the trade name the industry uses (2026-12-14: "mobile bin cabinet",
"Magazinschrank", "ארון מתכת עם דלתות וארקליות"), real models to ask for by name, and local
sellers you had not found by text search. Feed those to `vendor-identification`.
