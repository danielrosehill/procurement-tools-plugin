#!/usr/bin/env python3
"""Find a vendor's contact routes from its own website.

Usage:
    python3 -I contact_route.py <url> [--no-follow] [--max-pages N]

Fetches the given page, then up to N same-site pages that look like contact,
about, terms or privacy pages, and prints JSON:

    {
      "site": "example.co.il",
      "pages_fetched": [...],
      "emails": [{"value", "source_page", "kind", "flags"}],
      "whatsapp": [{"digits", "source_page"}],
      "phones": [{"value", "source_page"}],
      "forms": [{"page", "fields", "consent_checkbox", "submit_label"}],
      "title": "...",
      "prices": [...]
    }

kind:  "site_domain"  the address is on the vendor's own domain
       "free_mail"    gmail/walla/012 etc. published on the vendor's own site
       "other_domain" another domain published on the vendor's site
flags: "repaired_from:<raw>"  a malformed address was repaired (e.g. info@www.x)
       "unverified"           treat as doubtful; back it up with the site's form

Standard library only. Decodes legacy Hebrew pages (windows-1255 / iso-8859-8)
that do not declare UTF-8. Read-only: it never submits anything.
"""
import html
import json
import re
import sys
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
FREE_MAIL = ("gmail.com", "walla.co.il", "walla.com", "012.net.il", "013.net",
             "bezeqint.net", "netvision.net.il", "hotmail.com", "outlook.com",
             "yahoo.com", "zahav.net.il", "smile.net.il", "017.net.il")
JUNK = re.compile(r"\.(png|jpe?g|gif|webp|svg)$|sentry|wixpress|example\.|"
                  r"@sentry|domain\.com|email\.com|yourname|u003e", re.I)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
WA = re.compile(r"(?:wa\.me/|api\.whatsapp\.com/send\?phone=|whatsapp://send\?phone=)\+?(\d{9,15})")
TEL = re.compile(r"tel:([+\d][\d\- ]{7,16})")
IL_PHONE = re.compile(r"(?<!\d)(0(?:5\d|[2-4]|[89]|7\d)-?\d{3}-?\d{4}|1-?[78]00-?\d{2,3}-?\d{3})(?!\d)")
PRICE = re.compile(r"₪\s?[\d,]+(?:\.\d+)?|[\d,]+(?:\.\d+)?\s?₪")
FOLLOW = re.compile(r"contact|צור|צרו|יצירת|about|אודות|terms|תקנון|privacy|פרטיות|"
                    r"%D7%A6%D7%95%D7%A8|%D7%A6%D7%A8%D7%95|%D7%90%D7%95%D7%93%D7%95%D7%AA", re.I)
CONSENT = re.compile(r"מאשר|מסכים|דיוור|פרסומ|newsletter|consent|agree|privacy|פרטיות", re.I)


def fetch(url):
    url = urllib.parse.quote(url, safe=":/?&=%#+@,;~")
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "he,en;q=0.8"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read(3_000_000)
        ctype = r.headers.get("Content-Type", "")
        final = r.geturl()
    m = re.search(r"charset=([\w-]+)", ctype) or re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", raw[:4000], re.I)
    enc = m.group(1) if m else None
    if isinstance(enc, bytes):
        enc = enc.decode()
    for e in [enc, "utf-8", "windows-1255"]:
        if not e:
            continue
        try:
            return final, raw.decode(e)
        except (UnicodeDecodeError, LookupError):
            continue
    return final, raw.decode("utf-8", "ignore")


def site_of(url):
    host = urllib.parse.urlparse(url).hostname or ""
    return host[4:] if host.startswith("www.") else host


def text_of(page):
    page = re.sub(r"<script.*?</script>|<style.*?</style>", " ", page, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))


def forms_of(page, url):
    out = []
    for f in re.findall(r"<form\b.*?</form>", page, flags=re.S | re.I):
        fields = []
        for tag in re.findall(r"<(?:input|textarea|select)\b[^>]*>", f, re.I):
            t = (re.search(r'type=["\']?(\w+)', tag, re.I) or [None, "text"])[1].lower()
            if t in ("hidden", "submit", "button", "image"):
                continue
            label = (re.search(r'(?:placeholder|aria-label|name)=["\']([^"\']+)', tag, re.I) or [None, ""])[1]
            fields.append({"type": t, "label": html.unescape(label)[:60]})
        if not fields or all(x["type"] == "search" for x in fields) or len(fields) == 1 and "search" in fields[0]["label"].lower():
            continue
        ftext = text_of(f)
        sub = re.findall(r"<button[^>]*>(.*?)</button>|type=[\"']submit[\"'][^>]*value=[\"']([^\"']+)", f, re.S | re.I)
        sub_label = next((text_of(a or b).strip() for a, b in sub if (a or b).strip()), "")
        consent = None
        if any(x["type"] == "checkbox" for x in fields):
            m = CONSENT.search(ftext)
            if m:
                consent = ftext[max(0, m.start() - 60): m.start() + 140].strip()
        out.append({"page": url, "fields": fields, "consent_checkbox": consent, "submit_label": sub_label[:40]})
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    follow = "--no-follow" not in sys.argv
    max_pages = 4
    if "--max-pages" in sys.argv:
        max_pages = int(sys.argv[sys.argv.index("--max-pages") + 1])
        args = [a for a in args if a != str(max_pages)]
    start = args[0]
    site = site_of(start)
    queue, seen, result = [start], set(), {
        "site": site, "pages_fetched": [], "errors": [], "emails": [], "whatsapp": [],
        "phones": [], "forms": [], "title": None, "prices": []}
    emails, was, phones = {}, {}, {}
    while queue and len(result["pages_fetched"]) < max_pages + 1:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        try:
            final, page = fetch(url)
        except Exception as e:  # noqa: BLE001 - report and continue
            result["errors"].append({"url": url, "error": str(e)[:200]})
            continue
        result["pages_fetched"].append(final)
        if result["title"] is None:
            m = re.search(r"<title[^>]*>(.*?)</title>", page, re.S | re.I)
            result["title"] = html.unescape(m.group(1)).strip()[:200] if m else None
            result["prices"] = list(dict.fromkeys(PRICE.findall(text_of(page))))[:8]
        body = html.unescape(urllib.parse.unquote(page))
        for raw in set(EMAIL.findall(body)):
            if JUNK.search(raw):
                continue
            flags, value = [], raw.strip(".").lower()
            local, _, dom = value.partition("@")
            if dom.startswith("www."):
                flags += [f"repaired_from:{value}", "unverified"]
                dom = dom[4:]
                value = f"{local}@{dom}"
            kind = ("site_domain" if dom == site or dom.endswith("." + site) or site.endswith("." + dom)
                    else "free_mail" if dom in FREE_MAIL else "other_domain")
            emails.setdefault(value, {"value": value, "source_page": final, "kind": kind, "flags": flags})
        for d in WA.findall(body):
            was.setdefault(d, {"digits": d, "source_page": final})
        for t in TEL.findall(body) + IL_PHONE.findall(text_of(page)):
            norm = re.sub(r"[^\d+]", "", t)
            phones.setdefault(norm, {"value": t.strip(), "source_page": final})
        result["forms"] += forms_of(page, final)
        if follow and url == start:
            for href in re.findall(r'href=["\']([^"\'#]+)', page):
                absu = urllib.parse.urljoin(final, html.unescape(href))
                if site_of(absu) == site and FOLLOW.search(absu) and absu not in seen and absu not in queue:
                    queue.append(absu)
            queue = queue[:max_pages]
    result["emails"] = sorted(emails.values(), key=lambda e: ["site_domain", "free_mail", "other_domain"].index(e["kind"]))
    result["whatsapp"] = list(was.values())
    result["phones"] = list(phones.values())[:12]
    json.dump(result, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
