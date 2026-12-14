---
name: offers-digest
description: Digest the offers that have come back from a quote round - every reply read, prices normalised to VAT-inclusive delivered totals, each offer tested against the spec's dimensions and must-haves, a best-deal call, and what is still open - in one page the user (and their partner) can read in a minute. Use on "check the quotes", "which ones make sense", "what's the best deal so far", or after check-replies finds new offers.
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(cat *), Bash(date *), Bash(python3 *), Bash(git *)
---

# Offers digest

`quote-compare` ranks confirmed offers. The digest comes earlier and more often:
it takes whatever has arrived (full quotes, partial answers, declines, list
prices seen on sites) and says, today, what fits and what is cheapest.

## Inputs

- The replies: run `check-replies` first (it searches by vendor domain, so
  forwarded website-form replies and new addresses are included). Read
  attachments: vendors often put the real quote in a PDF.
- `spec.yaml` / `docs/spec-brief.md`: the must-haves and the items the purchase
  must hold or fit, with dimensions.
- The contact log, and any candidate table with list prices.

## Steps

1. **Normalise every price** to one basis: VAT-inclusive (locale rate; Israel
   18%), delivered to the user's city, with the options the spec needs (shelves,
   brakes, door). Keep the vendor's figures next to it ("1,600 + VAT + 2 × 80").
   Unknown delivery: show "+ delivery (asked)", never guess it.
2. **Fit test** each offer against the spec with arithmetic, not adjectives:
   - each must-have: met / not met / unconfirmed (and the deal-breaker first);
   - dimensions against what it must hold: e.g. internal depth vs the item's
     depth, how many items per level and in total, wasted depth, footprint in m²;
   - lead time and assembly against the deadline.
3. **Sort** into: quotes received, closed or declined (one line each, why), listed
   but not yet quoted (site prices, marked unconfirmed). A different approach that
   a vendor proposed (e.g. wall shelving instead of a trolley) gets its own row
   with what it gives up.
4. **Call it**: the cheapest offer that meets every must-have, the best fit, and
   the gap between them in money. Say what would change the call (a pending
   delivery price, an unconfirmed latch).
5. **Open items**: the one missing fact per vendor worth chasing; pass them to
   `check-replies` as one-line follow-ups.
6. Write `docs/offers-digest.md` (overwrite: it is a current-state view; history
   is in git), commit and push. Report the table and the call in the reply.

## Layout

One table: Offer | Size | each must-have | fits? (with the count) | price incl.
VAT | delivered | lead time | verdict. Then Closed, Not yet quoted, Best deal so
far (2-3 lines), Open. Under a page.

## Notes

- Partial answers are still offers: list them with the gaps marked.
- Never treat a list price as a quote, or a quote as accepted. Ordering and
  paying stay with the user.
- Share with a partner by email or message only when the user asks.
