---
name: written-rfq
description: Send a short written quote request by email, in the vendor's language (Hebrew right-to-left included) - one line of context, the requirements sheet or SKU, one ask (price delivered + lead time). Not a questionnaire. Use for B2B and specialist vendors who quote by email, when the user says "send them a quote request", "email these vendors", or drops a vendor link to contact.
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(cat *), Bash(date *), Bash(git *), Bash(python3 *)
---

# Written RFQ

The email counterpart of `contact-sellers` (which is a 2-4 line WhatsApp
recommendation ask). Use this when the vendor is a business that quotes in
writing: distributors, manufacturers, industrial and B2B suppliers.

## The rule: short, specific, one ask

Nobody fills in a questionnaire. A good RFQ is readable in ten seconds:

1. **One line of context**: what you want and that it's for <private/business>
   use in <city>.
2. **The spec**: the vendor's SKU or product link if there is one; otherwise
   the local-language block from `spec-brief` (at most ~6 bullets, numbers,
   deal-breaker first).
3. **One ask**: "price including VAT and delivery to <city>, and how soon".
   That's it. Assembly, pickup, alternatives: only if they genuinely decide the
   purchase, and then folded into the same sentence, not a numbered list.
4. Callback phone from the overlay. Sign-off with the first name.

Target: **under ~80 words of prose** plus the spec bullets. Lessons behind this
(2026-12): emails with a 4-item question list and a separate add-ons paragraph
got partial answers; vendors answer the price and skip the rest. Ask the rest
in the follow-up, only for the vendors whose price is worth pursuing.

**More than three or four requirements?** Put them in a one-page attachment
(`quote-request-sheet`, Hebrew RTL or English LTR) and keep the body to one
line, "details in the attached sheet", the ask and the phone.

Follow-ups are even shorter: one or two lines, only the missing fact
("what's delivery to Jerusalem?").

## Inputs

- `docs/spec-brief.md` (run `spec-brief` first if missing).
- The vendor: name, address, product URL/SKU if known. Contact route from
  `find-contact-route`.
- Overlay `quote_loop` (see README): `callback_phone`, `email.send_tool`,
  `email.call_via`, `email.cc` (people to copy on every RFQ, e.g. a partner),
  `email.from_name`, `email.include_signature`.
- Locale `written_rfq` block: language, direction, subject pattern, template,
  VAT wording, phrases.

## When not to email

If the vendor's product page has a "request a quote" button or form, use
`submit-contact-form` on that page instead: it is how the vendor wants quotes.
Email is for general queries (several products, "do you have something like
this"), vendors with no product form, and backups.

## Steps

1. **Dedupe** against the contact log: one operator, one RFQ (sister brands and
   shared phone numbers count as one; see `vendor-identification`).
2. **Make it specific to this vendor.** Look at the vendor's page: name its SKU
   or product and link it. A generic RFQ is the fallback, not the default.
3. **Draft** from the locale template. Subject: `<RFQ word>: <item> – <deal-breaker>, delivery to <city>`.
4. **Format for the language.** For right-to-left languages send HTML:
   - wrapper `<div dir="rtl" lang="he" style="direction:rtl;text-align:right">`,
     and `dir="rtl"` on every `<p>`, `<ul>`, `<li>`;
   - wrap numbers, ranges, SKUs, URLs and phone numbers in `<span dir="ltr">`
     so `2-3`, `80×72` and `02-123-4567` don't reverse;
   - send with `body_format: html` and no auto-signature, or put the signature
     in its own `dir="ltr"` block if the user's signature is LTR.
5. **Send** via the overlay's email tool with the overlay's CC. If the user
   asked to send ("send them quote requests"), that is the approval; otherwise
   show the draft first (`send_without_review`).
6. **Doubtful address → second route now.** If `find-contact-route` marked the
   address `unverified`, third-party-sourced, repaired, or one of two
   near-identical addresses, also run `submit-contact-form` (or WhatsApp) for
   the same vendor in the same pass. Don't wait for the bounce.
7. **Bounce check.** A few minutes after a batch, search the mailbox for
   delivery failures to the batch's addresses; on a bounce, re-run
   `find-contact-route` and resend to the corrected address.
8. **Log** one row per send: vendor, address, message ID, product/SKU, date.
   Then `save-vendor-contacts` if the overlay has a contacts tool.

## Notes

- Ask for **price including VAT** explicitly where the locale has VAT: B2B
  sites usually list ex-VAT prices.
- Never commit to buy, give a home address or pay. Ordering is the user's call.
- Thank decliners in one line and close their row; don't argue.
