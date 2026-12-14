---
name: save-vendor-contacts
description: Save every vendor contacted in a quote round to the user's address book as a full business card - phones, email, website, product page, address, and a note with what was asked, the quote and the status - deduped against existing contacts, and update the note as replies arrive. Use after RFQs go out, or when the user says "add them to my contacts".
allowed-tools: Read, Bash(cat *), Bash(python3 *)
---

# Save vendor contacts

Vendors the user may phone back later belong in their phone's contacts, not
only in a log file.

## Overlay

`quote_loop.contacts` in the user overlay:

- `search_tool`, `create_tool`, `get_tool`, `update_tool`: the user's contacts
  tools (e.g. a Google People API MCP), and `call_via` if they're reached
  through a proxy.
- `book`: which address book, if the user has several.

No contacts tool: skip, and say once that contacts aren't configured.

## Per vendor

1. **Dedupe**: search by business name, then by email domain, then by phone.
   - Match: fetch it, merge (keep existing phones and emails, add new ones), update.
     Update tools usually replace whole lists: pass the full merged list.
   - A similar name that is a different business: create a separate card.
2. **Card fields:**
   - name = business name;
   - organisation = trading name (local-script name in brackets);
   - title = one line on what they sell;
   - work email(s), work phone(s) in the locale's format, and say if a number
     is also WhatsApp;
   - website, plus the product page labelled `Product: <name>`;
   - address if the contact-route lookup found it (local script, with a
     transliteration in brackets).
3. **Note**: what was asked and when (with the message ID), the product/SKU and
   price seen, the current status (sent, quoted <price>, declined, bounced),
   and the project workspace name.
4. Batch many vendors through a small subagent if the round is large; it reports
   back a table: vendor | created/updated | id | missing fields.

## Keep it current

When `check-replies` logs a quote or a decline, update that vendor's note.
