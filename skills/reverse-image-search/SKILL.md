---
name: reverse-image-search
description: Identify a product from a photo or screenshot (reverse image search with Google Lens, Bing Visual Search, Yandex) and turn it into a model/SKU, the local-language search term and a first list of sellers in the user's country. Use when the user sends a photo of something they want ("find me this", "what is this called in Hebrew", "who sells this here"), or a product image with no name.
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
