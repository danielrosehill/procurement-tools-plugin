---
name: accessory-fit
description: Buy an accessory that has to fit a product the user already owns (a mount, stand, bracket, case, cover, adapter, cable, replacement part). Pulls the host product's spec sheet, extracts only the fit-critical values (envelope, weight, mounting interface, ports, clearances), turns them into a fit envelope, search terms and exclusion rules, and checks each candidate accessory against it. Use on "find a wall mount for my X", "a case that fits Y", "a stand for these speakers", "will this bracket fit", or any time one product's spec decides which second product to buy.
---

# Accessory fit

The recurring job: the user owns product A and wants product B that attaches to it,
holds it or goes over it. B is chosen by A's numbers, and A's numbers are rarely in
B's listing. Get A's numbers from the maker first, then shop.

Worked case (2026-12-14): wall mount for a pair of PreSonus Eris 3.5 monitors.
The owner's manual gave 210 x 141 x 164 mm (H x W x D) and about 1.5 kg per speaker,
with **no threaded inserts**. That one absence ruled out nearly every "speaker wall
bracket" on the marketplace, because those screw into the cabinet. The fit was a
platform or clamp-arm bracket, or a plain wall shelf at least 15 x 17 cm.

## 1. Identify the host product exactly

Model, generation and variant (`Eris 3.5` vs `Eris 3.5 2nd Gen` vs `Eris 3.5BT`).
Generations often change dimensions or drop a mounting point. If the user has only a
photo or a trading name, run `product-identifiers` first.

## 2. Pull the host's spec sheet

Run `spec-sheet-retrieval` for the host, limited to the fit-critical fields below.
Manufacturer product page, then owner's manual, then a distributor mirror
(B&H, Thomann, manualslib). The manual usually has the drawings: rear panel,
mounting holes, ports.

Cross-check two documents when they disagree. The Eris 3.5 is listed as 162, 164 and
164 mm deep across three PreSonus documents; take the larger figure and note it.

## 3. Extract the fit set

Record only what decides fit, each with its source document:

| Field | Why it matters |
|---|---|
| Envelope H x W x D (mm) | Platform, clamp range and case interior |
| Weight per unit (kg) | Load rating, with 2x margin for anything wall-mounted |
| Mounting interface | Threaded inserts (M5, M6, 1/4"-20, 3/8"), VESA pattern, keyhole slots, pole socket (35 mm), magnet, none |
| Footprint and base shape | Flat base? Feet? A sloped or curved base sits badly on a tray |
| Rear clearance | Rear ports, heatsinks, cable exits; a bass port against a wall changes the sound |
| Cable exits and connectors | Where cables leave, and whether a clamp arm blocks controls |
| Orientation constraints | Must stay upright? Tweeter height? Vents that must not be covered? |

**Record what is absent.** "No threaded inserts" or "no VESA" is the most useful
line in the record, because it removes a whole product class.

## 4. Turn it into a fit envelope and search plan

Write a short block (in the run folder or the reply):

```
Host: PreSonus Eris 3.5 (2nd Gen), pair
Envelope: 210 H x 141 W x 164 D mm, 1.55 kg each (manual 2023, Part# 70-52000195-A)
Interface: none (no inserts, no keyhole) -> needs platform, clamp or shelf
Accessory must: platform >= 150 W x 170 D mm, or clamp range covering 141 mm; load >= 3 kg each
Exclude: screw-plate / hook-plate brackets, VESA-only mounts, pole adapters
Search terms: "bookshelf speaker wall mount platform", "speaker wall shelf", "clamp speaker wall mount"
```

The exclusions matter more than the search terms. Marketplace titles for a class
("speaker wall mount") mix incompatible mechanisms. Without the exclusion rule every
top result looks plausible.

## 5. Check candidates against the envelope

For each candidate, read the listing's own numbers, often only in the gallery images.
Mark each requirement `fits`, `does not fit` or `unknown`. Unknown is not a pass.
Typical traps:

- "Universal" means a mechanism class, not a size. Read the platform or clamp range.
- A photo showing a speaker on the mount does not show a speaker of *your* size.
- Load ratings on cheap brackets are rarely tested. Keep the 2x margin.
- Size variants sit on one listing. Pick the variant by the envelope, not by price.
- Shipping can decide it. Heavy steel brackets often ship non-consolidated at a
  cost greater than the item (2026-12-14: US $42-139 to Israel on US $20-50 items),
  while a lighter shelf ships free on the consolidated service.

Hand to `evaluation-matrix` when there are more than three candidates, or to the
marketplace plugin for the cart.

## 6. Report

Lead with the pick, then the host values it was checked against, with sources:

```
Pick: <accessory, variant, price, delivered>
Fits: platform 230 x 190 mm >= 141 x 164 mm footprint; load ok for 1.55 kg (rating not published)
Host source: <manufacturer doc, revision>
Ruled out: screw-plate brackets (host has no inserts); <others with reason>
Unknown: <what the listing does not state>
```

Save the host's fit set when the product is one the user keeps (an inventory or
spec library), so the next accessory for it starts at step 4.

## Hands off to

- `spec-sheet-retrieval` for the host document itself.
- `evaluation-matrix` for a multi-candidate fit table.
- `marketplace-handoff` for the shop-specific search and cart.
