---
name: submit-contact-form
description: Send a quote request the way the vendor asks for it - the product page's "request a quote" button or form, a quote cart, or a contact form - in a real browser, and confirm it went through. The default route for any request about a specific product; email is for general queries. Use whenever a product page has a quote button or form, when the vendor's email is missing or doubtful, or when the user says "use their form" or "do it through the website".
allowed-tools: Read, Write, Edit, Bash(cat *), Bash(date *)
---

# Submit a contact form

Needs a real browser tool (e.g. Claude in Chrome). Without one, give the user
the text to paste and the form URL.

## Follow the vendor's own route

**If the product page has a quote button or form, that is the route.** The
vendor built it so requests arrive tagged with the product, in their CRM, with
the fields they need (quantity, product code). It gets answered faster and by
the right person than an email to a general inbox. Use email only for a general
query with no single product, or as the backup when the form fails.

## Which form

In order of preference:

1. **Product-page enquiry form** ("רוצה הצעת מחיר", "Request a quote" on the
   product page): it records which product you mean.
2. **Contact page form** (`/צור-קשר`, `/contact`).
3. **Quote cart** ("add to quote" then "my quote"). Useful for several SKUs,
   but often the most fragile (see below).

`find-contact-route` lists the forms and fields it saw.

## Filling it

- Name, email, phone: the overlay's `sender` profile (`sender.<lang>`, or a
  named profile such as `sender.shared` when its `use_when` matches the
  purchase, e.g. a household buying together: then its joint email goes on the
  form so replies reach everyone), else `callback_phone` and the user's name and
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

**Pre-ticked marketing boxes:** untick them unless submission needs them (then
ask). Leaving them ticked signs the user up for mailings.

Never solve a CAPTCHA or a "security code / type these digits" field
(קוד אבטחה). Fill everything else, untick marketing, and hand the form to the
user: name the tab, and say they only need to type the code and press send.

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
