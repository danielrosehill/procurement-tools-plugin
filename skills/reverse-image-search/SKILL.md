---
name: reverse-image-search
description: Identify a product from a photo, screenshot or AI render (reverse image search with Google Lens, Bing Visual Search, Yandex) and turn it into a model/SKU, the local-language search term and a first list of sellers in the user's country. Use when the user sends a photo of something they want ("find me this", "what is this called in Hebrew", "who sells this here"), or a product image with no name, or after `render-mockups` to find real products that look like the render.
allowed-tools: Read, Write, Edit, WebSearch, WebFetch, Bash(python3 *), Bash(cat *)
---

# Reverse image search

A photo is a vague want; the goal is to make it specific (see `spec-brief`'s
ladder): a model or SKU, else the trade name and the local search term vendors
use.

## Privacy first

The image leaves the machine. Say so in one line before uploading. If it shows
a home interior, people or documents, crop to the object first (any local image
tool), and never upload it to a service the user hasn't used before without
saying which one.

## Engines (run two, they disagree usefully)

Through a real browser where possible; engines' APIs are paywalled or absent.

| Engine | How | Good for |
|---|---|---|
| Google Lens | `https://lens.google.com/` upload, or Google Images camera icon. Add `&hl=<lang>&gl=<country>` to bias to local shops | Retail products, local listings, Hebrew results with `hl=he&gl=il` |
| Bing Visual Search | `https://www.bing.com/visualsearch` upload | Exact product matches, "shop similar" |
| Yandex Images | `https://yandex.com/images/` camera icon | Industrial and B2B items, near-duplicates of catalogue photos |

If the image is already online (a listing photo), pass its URL instead of
uploading: `https://lens.google.com/uploadbyurl?url=<encoded>`.

## Localise with one word in the local language (the main trick)

After the image search runs, type **one local-language word** into the engine's "add to
your search" box (Google Lens) next to the image: a product word or "price", e.g. Hebrew
מחיר (price), ארקליות, עגלה, ארון. The results switch to shops writing in that language,
which in practice means local stores. This beats filtering by country domain (`site:co.il`),
because many local shops are on `.com` or other domains. A short phrase works too
("ארון ארקליות נייד עם דלתות ישראל"). Try two or three words and keep the one that returns
the most on-target shops. (User's own method, confirmed 2026-12-14.)

## From a render

When the image is an AI render from `render-mockups`, nothing online matches it exactly,
which is the point: every hit is a real product that looks like the want.

1. Use the clean render, without labels (labels pull in text matches).
2. Upload it, or stage it for a URL and open
   `https://lens.google.com/uploadbyurl?url=<encoded>` in a real browser.
3. Read the plain result first: it names the category in the trade's words (2026-12-14:
   a lockable mobile cabinet with bins came back as "mobile bin cabinet" from Durham,
   Global Industrial, Kaiserkraft, Ameco).
4. Then add the local-language word (above). That run gave the local sellers and exact
   models (Compactus "ארון מתכת עם דלתות ו-24 ארקליות Picking Box Air", Mugrabi arkalit
   stands, SIGNET mobile stations) that text search had missed.
5. Take the trade names into the RFQ wording and the sellers into `vendor-identification`.

## Steps

1. Crop, tell the user, upload to two engines.
2. From matches, collect: **brand + model / SKU**, the generic trade name, and
   the **local-language term** (from local shop titles in the results). Keep 3-5
   term variants: industries use several names for one thing (e.g. עגלת רשת,
   עגלת כלוב, עגלת ליקוט, עגלת כלוב מאובטח). Test which term returns the most
   on-target results and mark it as the primary term.
3. Note any local sellers and prices seen in the results (domain, product URL).
4. Write findings to the workspace (`docs/image-search.md`): engine, matched
   model, term variants with the primary marked, sellers seen. Feed them to
   `spec-brief` and `vendor-identification`.

## Notes

- A visually identical item can be a different spec (size, load, door). Treat a
  match as a lead; confirm dimensions on the seller's page.
- Screenshots of a shop page are easier: read the domain, product name and
  price straight from the image before searching.
