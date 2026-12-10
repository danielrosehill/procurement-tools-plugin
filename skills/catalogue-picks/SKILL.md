---
name: catalogue-picks
description: From a catalogue walk-through (notes/items.yaml from catalogue-walkthrough), pull the items relevant to one person, room or project - including ones the reader tied to them only in passing - into a page-ordered read-out list with SKUs, prices and the reader's own words, ready to flip through on camera or send. Can also search the transcripts for something half-remembered ("there was a clever one for the books"). Use on "which pages were for X", "give me a list of pages to read out", "what did I say about Y in the catalogue", "make a video run-sheet from my catalogue notes".
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(uv *), Bash(ls *)
---

# Catalogue picks

The walk-through is in catalogue order. A person or project needs a slice of it: their items, in page
order, so the reader can flip straight through. This skill makes that slice.

Input: `notes/items.yaml` and `transcripts/` from `catalogue-walkthrough`. Output:
`notes/picks-<slug>.md` (and a section in the PDF if asked).

## Steps

1. **Who or what.** A person, room, project or need ("general storage incl. fragile dishes"). Ask for the
   *purpose* if it isn't clear; the same items read differently for moving versus long-term storage, and
   getting this wrong is the usual first mistake.
2. **Search beyond the `for:` tags.** Readers tie items to people in passing. Search the transcripts for:
   - the names, including ASR misspellings (one run heard "Emmet and Anne" as "Emun and Dean"; grep loose
     patterns and read around hits);
   - the need, in plain words ("books", "dishes", "fragile");
   - discovery phrases when the user half-remembers: "clever", "never seen", "haven't seen", "didn't know",
     "nice idea", "the dream", "brilliant".
   Read each hit with a minute of context either side: the item named just before or after is often the one
   meant.
3. **Fill gaps from the need, and label them.** If the person's need is covered by items the reader didn't
   tie to them, add them under a separate heading ("also fits"), never mixed with what the reader said.
   If the catalogue in hand lacks a category (a material-handling edition has no packing materials), say
   so, and point to the supplier's main or online catalogue with its own page numbers, marked as such.
4. **Write the read-out list** in page order:

   | Page | Item | SKU | Price | Why (reader's words, or "also fits") |

   Then each item's transcript reference (`recording @ MM:SS`) so the user can replay it. Pages placed by
   inference (said between p. 70 and p. 74) carry `~`, until a photo confirms them.
5. **Half-remembered item**: give the best match with the quote and timestamp, and the runners-up. Don't
   present a guess as the answer.

Keep the list private when it names people; it goes in the private notes repo, not a public template.
