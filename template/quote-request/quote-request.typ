// One-page quote request sheet. Data: quote-request.json next to this file
// (or --input data=<path>). Renders right-to-left when "dir" is "rtl".
// typst compile quote-request.typ quote-request.pdf
#let d = json(sys.inputs.at("data", default: "quote-request.json"))
#let is-rtl = d.at("dir", default: "ltr") == "rtl"
#let L = d.at("labels", default: (:))
#let lab(k, en) = L.at(k, default: en)

#set page(paper: "a4", margin: (x: 18mm, y: 16mm),
  footer: align(center, text(8pt, fill: gray)[#d.at("footer", default: "")]))
#set text(lang: d.at("lang", default: "en"), dir: if is-rtl { rtl } else { ltr },
  font: d.at("fonts", default: ("IBM Plex Sans Hebrew", "IBM Plex Sans", "DejaVu Sans")), size: 10.5pt)
#set par(justify: false, leading: 0.6em)
#show link: set text(fill: rgb("#1a5fb4"))

#let accent = rgb("#2b4c7e")
#grid(columns: (1fr, auto), gutter: 8pt,
  [#text(20pt, weight: "bold", fill: accent)[#d.at("title", default: lab("title", "Quote request"))]
   #linebreak() #text(12pt)[#d.item]],
  align(if is-rtl { left } else { right }, text(9pt)[
    #lab("date", "Date"): #d.at("date", default: "") \
    #if "ref" in d [#lab("ref", "Ref."): #d.ref \ ]
    #d.from.name \ #d.from.at("phone", default: "") \ #d.from.at("email", default: "")
  ]))
#line(length: 100%, stroke: 1.2pt + accent)

#if "summary" in d [#text(11pt)[#d.summary] #v(2pt)]

#if d.at("sku", default: "") != "" or d.at("link", default: "") != "" [
  #block(fill: rgb("#eef3fa"), inset: 8pt, radius: 3pt, width: 100%)[
    #if d.at("sku", default: "") != "" [*#lab("sku", "Item / SKU"):* #d.sku \ ]
    #if d.at("link", default: "") != "" [*#lab("link", "Product page"):* #link(d.link)[#d.link]]
  ]]

#let reqs = d.at("requirements", default: ())
#if reqs.len() > 0 [
  #text(12pt, weight: "bold", fill: accent)[#lab("requirements", "Requirements")]
  #table(columns: (auto, 1fr, auto), stroke: 0.5pt + luma(200), inset: 6pt,
    fill: (x, y) => if y == 0 { luma(235) },
    [*#lab("feature", "Feature")*], [*#lab("spec", "Specification")*], [*#lab("priority", "Priority")*],
    ..reqs.map(r => (
      [#r.label], [#r.value],
      {
        if r.at("key", default: false) { strong(lab("dealbreaker", "Must (key)")) }
        else if r.at("must", default: true) { lab("must", "Must") }
        else { lab("nice", "Nice to have") }
      },
    )).flatten())
]

#if d.at("not_needed", default: ()).len() > 0 [
  *#lab("not_needed", "Not needed"):* #d.not_needed.join(", ") #v(2pt)]

#let log = d.at("logistics", default: (:))
#if log.len() > 0 [
  #text(12pt, weight: "bold", fill: accent)[#lab("logistics", "Quantity and delivery")]
  #table(columns: (auto, 1fr), stroke: 0.5pt + luma(200), inset: 6pt,
    ..log.pairs().map(((k, v)) => ([*#k*], [#v])).flatten())
]

#if d.at("addons", default: ()).len() > 0 [
  *#lab("addons", "Also of interest (optional)"):* #d.addons.join("; ") #v(2pt)]

#if "image" in d [#align(center, image(d.image, height: 45mm))]

#v(4pt)
#block(stroke: 1pt + accent, inset: 9pt, radius: 3pt, width: 100%)[
  *#lab("ask", "Please quote")*: #d.ask]
