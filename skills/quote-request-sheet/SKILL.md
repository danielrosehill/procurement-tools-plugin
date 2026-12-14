---
name: quote-request-sheet
description: Render the requirements as a one-page quote request PDF (Hebrew right-to-left or English left-to-right) to attach to a short email - lighter than a formal business RFQ, clearer than requirements typed into an email body. Use when sending written quote requests, when the user says "attach a spec sheet", "make a quote request document", or when the ask has more than three or four requirements.
allowed-tools: Read, Write, Edit, Bash(typst *), Bash(cp *), Bash(mkdir *), Bash(date *), Bash(pdftoppm *), Bash(git *)
---

# Quote request sheet

The email says one line and the ask; the sheet carries the detail. Vendors
forward an attachment to whoever prices it and keep it on file. A formal RFQ
(`rfq-package`, a business's branded RFQ) has terms, line numbers and validity
dates; this sheet is the informal version for a private or small purchase:
item, requirements table, what is *not* needed, quantity and delivery, one ask.

## Inputs

- `docs/spec-brief.md` (`spec-brief`): the sheet is rendered from it, never
  written separately.
- Sender details from the user overlay, never from the plugin:
  `quote_loop.sender` = `{name, phone, email}` per language
  (e.g. `sender.he`, `sender.en`), or a named profile (e.g. `sender.shared.he`)
  whose `use_when` matches the purchase; else `callback_phone` and ask once for name.
- Template: `${CLAUDE_PLUGIN_ROOT}/template/quote-request/`:
  `quote-request.typ`, `quote-request.he.example.json` (RTL),
  `quote-request.en.example.json` (LTR).

## Steps

1. Copy the template folder into the workspace as `quote-request/`.
2. Write `quote-request/<lang>.json` from the example for each language you will
   send (Hebrew vendors get `he`, others `en`). Fill:
   - `item`, `summary` (one line: use and buyer type), `sku` / `link` when the
     sheet is for one vendor's product (otherwise leave empty: one generic sheet);
   - `requirements`: 3-6 rows, deal-breaker first with `"key": true`, `"must":
     false` for nice-to-haves; numbers with units;
   - `not_needed`, `logistics` (quantity, delivery city and deadline, pickup,
     buyer), `addons` (one line or empty), `ask` (price incl. VAT delivered +
     lead time);
   - `ref`: `QR-<date>-<nn>`, `date` in the locale's format, `from` from the
     overlay sender;
   - optional `image`: a product or sketch image in the folder (no home
     interiors).
3. Render:
   `typst compile --root <workspace> quote-request/quote-request.typ quote-request/<file>.pdf --input data=quote-request/<lang>.json`
   File name in the vendor's language reads well on their side, e.g.
   `בקשה להצעת מחיר - עגלת כלוב.pdf` / `Quote request - cage trolley.pdf`.
4. **Look at it** before sending: `pdftoppm -png -r 60 -singlefile` and view the
   image. Check RTL order, that numbers and SKUs did not reverse, one page.
5. Attach via the email tool's attachment option in `written-rfq`; the email
   body then shrinks to: one line, "the details are in the attached sheet", the
   ask, phone.
6. Commit the JSON and PDF to the workspace.

## Notes

- Hebrew font: `IBM Plex Sans Hebrew` (falls back to DejaVu Sans). Override with
  `"fonts"` in the JSON.
- `labels` in the JSON localise every heading; the Hebrew example has a full set.
- Per-vendor sheets (with their SKU and link) are worth it for the shortlist;
  the first broadcast round can use one generic sheet.
