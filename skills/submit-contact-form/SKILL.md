---
name: submit-contact-form
description: Send a quote request through a vendor's website - contact form, product-page enquiry form or quote cart - in a real browser, and confirm it actually went through. Use when the vendor has no usable email, when its email is doubtful, or when the user says "use their contact form" or "do it through the website".
allowed-tools: Read, Write, Edit, Bash(cat *), Bash(date *)
---

# Submit a contact form

Needs a real browser tool (e.g. Claude in Chrome). Without one, give the user
the text to paste and the form URL.

## Which form

In order of preference:

1. **Product-page enquiry form** ("רוצה הצעת מחיר", "Request a quote" on the
   product page): it records which product you mean.
2. **Contact page form** (`/צור-קשר`, `/contact`).
3. **Quote cart** ("add to quote" then "my quote"). Useful for several SKUs,
   but often the most fragile (see below).

`find-contact-route` lists the forms and fields it saw.

## Filling it

- Name, email, phone: the overlay's `callback_phone` and the user's name and
  email. Never a home address, ID number or payment details.
- Message: the `written-rfq` text cut to 2-4 lines: item or SKU, the
  deal-breaker, "price incl. VAT delivered to <city>". Mention that an email was
  also sent if one was, so they reply once.
- **Form with no message field** (name + phone only): put a one-line summary
  in the name or company field ("<Name> – quote for 70×80 cage with braked casters"). Better than an empty lead.
- Subject / product dropdowns: pick the product or "quote request".

## Consent boxes

Check what the box says before touching it:

- **Privacy policy / terms acceptance** required to submit, or
- **Marketing consent** ("ולשימוש לצרכים פרסומיים", newsletter).

Ticking either is accepting terms on the user's behalf: **ask the user first**,
batched ("3 forms need a consent tick: A (privacy), B (marketing), ...").
The user's yes is per form. If ticking is refused or blocked, leave the form
filled, keep the tab open if the user may finish it, and rely on email.

Never solve a CAPTCHA. If one appears, hand the form to the user.

## Confirming it went through

Success is a **thank-you page or an on-page success message** ("ההודעה נשלחה",
"הטופס נשלח בהצלחה", "/thanks"). Not a success:

- a JavaScript alert such as "אירעה שגיאה במהלך שליחת הטופס" (common on
  ASP.NET quote carts): dismiss it, then try the product-page form instead;
- the same page with fields still filled and no message;
- a validation tooltip on a checkbox or field.

After a success the vendor often forwards the submission internally and
replies from a different address (e.g. `office@` → `sales@`, subject "FW: new
message from the website"). Tell `check-replies` to search by the vendor's
domain, not only the thread.

## Log

One row per attempt: vendor, form URL, fields used, result (success page /
alert text / blocked on consent), date. Failed attempts are logged too.
