---
name: spec-brief
description: Turn a want into a one-page requirements sheet a supplier can quote from in a minute - SKU or model if known, else ranked must-haves with numbers, quantity, delivery city and deadline - plus a short local-language version for outreach. Use before any written quote request, when the user says "I'm looking for X", "write up what we need", or when replies show vendors didn't understand the ask.
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Bash(cat *), Bash(date *), Bash(git *)
---

# Spec brief

A supplier answers fast when it can see exactly what to price. The brief is that
page: short, specific, numeric. It is the source every outreach message is cut
from (`written-rfq`, `contact-sellers`, `submit-contact-form`), so all vendors
get the same ask and the quotes stay comparable.

**The principle: the more specific, the better the replies.** In order of
strength:

1. **A SKU / model number at this vendor** ("C103 secure cage", "EQ-ST-CART-760").
   Vendors price a SKU in one line.
2. **A model or product page URL** ("this product: <link>").
3. **A requirements sheet with numbers** (dimensions, load, count, finish).
4. A description in words. Weakest: invites a phone call, or silence.

Always push the ask up this ladder before sending: look for the vendor's own SKU
for the item on its site and name it.

## Inputs

- The user's want, in their words, plus anything already established (photos,
  links, measurements, what it must hold).
- Existing `spec.yaml` (`spec-as-code`) if the workspace has one; the brief is a
  readable view of it, never a second source of truth.
- Locale profile `${CLAUDE_PLUGIN_ROOT}/locales/<locale>.json` for language and
  `written_rfq` conventions.

## Steps

1. **Pin the numbers.** Derive dimensions from what the item must hold or fit
   (e.g. bin sizes → minimum internal depth). Write each as a number with a
   unit and a tolerance or minimum, not "compact".
2. **Rank the requirements.** 3-5 must-haves, most important first, and say
   which one is the deal-breaker. Then nice-to-haves. Then an explicit
   **not needed** line (e.g. "no padlock needed, a latch is enough"): it stops
   vendors upselling and widens the field.
3. **Logistics block:** quantity, delivery city, deadline ("needed this week"),
   pickup acceptable or not, assembled or flat-pack preference.
4. **Buyer line:** private / home use or business. Many B2B vendors don't sell
   to private buyers; saying it up front gets the "no" fast instead of never.
5. **Add-ons**, one line: other items the same vendor could quote in the same
   reply (e.g. extra bins). Keep it to one line or drop it.
6. **Write two outputs** in the workspace:
   - `docs/spec-brief.md`: English, the full sheet (the table below).
   - The **local-language block**: at most ~6 bullet lines, numbers in Latin
     digits, model names in Latin script. This is what goes into messages.
7. Commit if the workspace is a git repo.

## Sheet layout

| Field | Example |
|---|---|
| Item | Secure mesh cage trolley (עגלת כלוב מאובטח) |
| SKU / link (if known) | Vendor SKU or product URL |
| Must-have #1 (deal-breaker) | Braked casters, at least 2 |
| Must-haves | Latching door; 2-3 shelves; internal depth ≥ 36 cm |
| Size | As compact as possible; footprint ≤ 80 × 72 cm |
| Not needed | Padlock / key lock |
| Quantity | 1 |
| Delivery | Jerusalem, as soon as possible; pickup also fine |
| Buyer | Private, home use |
| Add-ons | No. 2/3 parts bins, 2 Euroboxes |

## Notes

- One page. If the sheet grows past a page, the extra belongs in `spec.yaml`,
  not in front of a supplier.
- Update the brief when replies show a misunderstanding, and use the new
  version for every later message.
