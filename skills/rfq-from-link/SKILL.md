---
name: rfq-from-link
description: The user drops vendor or product links (or phone screenshots of a vendor page) one at a time; for each, read the product and SKU, find the contact route, send a short product-specific quote request, back it up with the site's form if the address is doubtful, save the vendor to contacts and log it. Use when the user pastes a URL or screenshot mid-search with "send this one a quote request" or just the link.
allowed-tools: Read, Write, Edit, Glob, Grep, WebFetch, Bash(python3 *), Bash(curl *), Bash(cat *), Bash(date *), Bash(git *)
---

# RFQ from a dropped link

The user is browsing on their own (often on a phone) and feeding finds in.
Keep up: each link is a small, complete job, done without asking.

## Per link

1. **Read it.** Run `find-contact-route` on the URL. From the page take the
   product name, the **vendor's SKU**, the listed price (note ex-VAT if the site
   says so) and the key spec that matters for this purchase.
   - **Screenshot instead of a link:** read the domain, email, phone and product
     name from the image. If the URL is cut off, search the site for the product
     name; if still unknown, send the general RFQ and say the product link was
     missing.
2. **Already contacted?** Check the contact log by operator, domain, phone and
   email. If yes, tell the user in one line ("already emailed on <date> at
   <address>") and only send again if this is a different product worth asking
   about.
3. **Fit check in one line.** If the product plainly fails a must-have (e.g. an
   open cart when a door is required), say so, and ask in the RFQ whether the
   closed version exists, rather than skipping the vendor.
4. **Send the vendor's way.** If the page has a quote button or product form
   (`find-contact-route` lists forms; look for "הצעת מחיר" / "לחץ כאן" /
   "קבלו הצעה"), use `submit-contact-form` on it, with the SKU and the
   one-line ask. Otherwise `written-rfq` naming the SKU and linking the page.
   Email as a backup only if the form fails or the route is doubtful.
5. **Save** with `save-vendor-contacts`.
6. **Log and commit** (contact log + any candidate table in the workspace).
7. **Report** in one or two lines: vendor, product and price seen, where it was
   sent, anything the user must do (consent tick, CAPTCHA).

Batch several links in one go when the user drops them together; the per-link
steps run in parallel where they don't write the same file.
