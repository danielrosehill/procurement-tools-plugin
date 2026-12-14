---
name: find-contact-route
description: Find how to reach a vendor from its own website - email, WhatsApp, phone, contact or quote forms - and grade each route's confidence (on the vendor's own site, repaired, third-party, guessed). Use when a vendor link has no obvious email, when an address bounced, or before sending any RFQ to a new vendor.
allowed-tools: Read, Bash(python3 *), Bash(curl *), WebFetch, WebSearch
---

# Find contact route

## Run the script first

```bash
python3 -I ${CLAUDE_PLUGIN_ROOT}/scripts/contact_route.py "<vendor or product URL>" --max-pages 4
```

It fetches the page plus up to N same-site contact / about / terms / privacy
pages (desktop browser user agent; decodes legacy Hebrew `windows-1255` pages)
and prints JSON: `emails` (with `kind` and `flags`), `whatsapp` (wa.me digits),
`phones`, `forms` (fields, consent checkbox text, submit label), page `title`
and visible `prices`. Read-only; it never submits.

## The vendor's preferred route comes first

A product-page quote button or form beats every email address below: it is the
channel the vendor set up for quotes. Report it as the best route for a
product-specific request; the graded email is for general queries and backup.

## Grade the routes

| Grade | Meaning | Use |
|---|---|---|
| **A** | Email on the vendor's own site and domain | Email alone is fine |
| **B** | Free-mail address (gmail etc.) published on the vendor's site | Email; watch for bounces |
| **C** | Repaired (`info@www.x` → `info@x`), two near-identical addresses on the site (e.g. `tkoma2025` and `tkuma2025`), or found only on a directory / third-party listing | **Doubtful**: email *and* a second route (form or WhatsApp) in the same pass |
| **D** | Guessed (`info@domain`) or from an address-finder service | Last resort; form or WhatsApp first |

Near-identical addresses: send to the one in the site's footer or contact page,
log both, and if it bounces switch to the other.

## When the script finds nothing

Escalate in order, two or three tries each:

1. The site's footer, `/contact`, `/צור-קשר`, terms and privacy pages
   (Israeli terms pages often carry the company email and ח.פ.).
2. A real browser (JS-rendered sites, emails behind click-to-reveal).
3. Search: `"<business name>" אימייל OR מייל OR @` and the business's Google
   Maps / directory listing (grade C).
4. A domain email-finder (e.g. Hunter.io domain search) if the user has one
   configured: overlay `quote_loop.email_finder.tool`. Grade D unless the
   finder marks the address verified.
5. No email at all: WhatsApp (05x mobile or wa.me link), the site's form
   (`submit-contact-form`), or a phone call script for the user.

## Same company, different names

Before contacting, check the result against the contact log: same phone,
address, WhatsApp number or company number (ח.פ.) under another brand or domain
means the vendor is already contacted. Log the alias against the existing row.

## Output

One line per vendor for the caller: best route, grade, backup route, and
anything odd (repaired address, two addresses, form needs a consent tick).
