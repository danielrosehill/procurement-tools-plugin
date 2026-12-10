// Catalogue walk-through notes, rendered from notes/items.yaml (catalogue-walkthrough skill).
// Copy into the workspace root, then:
//   typst compile notes.typ output/<name>.pdf \
//     --input title="Uline Material Handling, Fall/Winter 2026/27" --input date=2026-12-10 \
//     --input photos=photos-small --input reader="Daniel"
// `photos` is a folder of (ideally downscaled) page photos; set --input photos= to "" to omit them.

#let title = sys.inputs.at("title", default: "Catalogue notes")
#let date = sys.inputs.at("date", default: "")
#let reader = sys.inputs.at("reader", default: "")
#let photo-dir = sys.inputs.at("photos", default: "photos")
#let items = yaml("notes/items.yaml")

#set document(title: title)
#set page(paper: "a4", margin: (x: 16mm, y: 16mm),
  footer: context [#set text(8pt, gray); #title #h(1fr) #counter(page).display()])
#set text(font: ("Inter", "Noto Sans", "DejaVu Sans"), size: 9.5pt, fallback: true)
#show heading.where(level: 1): set text(16pt)
#show heading.where(level: 2): set text(11pt)

#let verdict-colour = (
  "want": rgb("#1b7f3b"), "maybe": rgb("#b7791f"),
  "interesting": rgb("#2b6cb0"), "ruled-out": rgb("#888888"),
)
#let chip(v) = box(fill: verdict-colour.at(v, default: gray).lighten(80%), inset: (x: 4pt, y: 2pt), radius: 3pt,
  text(7.5pt, fill: verdict-colour.at(v, default: gray), weight: "bold", upper(v)))
#let arr(it, k) = { let v = it.at(k, default: none); if v == none { () } else { v } }
#let page-label(it) = if it.at("page_inferred", default: false) [\~#it.page] else [#it.at("page", default: "?")]

// ---- Cover
#align(center)[
  #v(30mm)
  #text(24pt, weight: "bold", title) \
  #v(4mm)
  #text(12pt)[Reading notes#if reader != "" [ by #reader]#if date != "" [, #date]] \
  #v(6mm)
  #text(10pt, gray)[#items.len() items · page, SKU, price and the reader's own comment for each]
]
#v(1fr)
#text(8pt, gray)[Prices and SKUs as printed in, or read aloud from, the printed catalogue on the date above; check current
prices with the supplier. `~` before a page number: page inferred from position, not printed on the photo.
SKUs marked † were heard in the dictation but not confirmed on a photo.]
#pagebreak()

// ---- Quick list
= At a glance
#table(columns: (auto, 1fr, auto, auto, auto), stroke: 0.3pt + gray, inset: 4pt,
  table.header([*Page*], [*Item*], [*SKU*], [*Price*], [*Verdict*]),
  ..items.map(it => (
    page-label(it), [#it.item],
    [#arr(it, "skus").join(", ")#if it.at("skus_unconfirmed", default: false) [†]],
    [#it.at("price", default: "")], chip(it.at("verdict", default: "interesting")),
  )).flatten())
#pagebreak()

// ---- Detail by section
= Notes
#let last-section = state("sec", "")
#for it in items {
  let sec = it.at("section", default: "")
  context if last-section.get() != sec [== #sec]
  last-section.update(sec)
  block(breakable: false, width: 100%, inset: (y: 4pt), stroke: (bottom: 0.3pt + gray))[
    #grid(columns: (1fr, auto), gutter: 8pt,
      [
        *#it.item* #h(4pt) #chip(it.at("verdict", default: "interesting")) \
        #text(8.5pt, gray)[p. #page-label(it)
          #if it.at("skus", default: none) != none and it.skus.len() > 0 [· #it.skus.join(", ")#if it.at("skus_unconfirmed", default: false) [†]]
          #if it.at("price", default: none) != none [· #it.price]
          #if it.at("ref", default: none) != none [· #it.ref]] \
        #if it.at("specs", default: none) != none [#text(8.5pt)[#it.specs] \ ]
        #if it.at("said", default: none) != none [#emph["#it.said"]]
        #if it.at("for", default: none) != none and it.for.len() > 0 [ \ #text(8pt, gray)[for: #it.for.join(", ")]]
      ],
      if photo-dir != "" and it.at("photos", default: none) != none and it.photos.len() > 0 {
        image(photo-dir + "/" + it.photos.at(0), width: 32mm)
      },
    )
  ]
}

// ---- Indexes
#pagebreak()
= Index by tag
#let tags = items.map(it => arr(it, "for")).flatten().dedup().sorted()
#for t in tags [
  == #t
  #for it in items.filter(it => t in arr(it, "for")) [
    - p. #page-label(it) · #it.item#if it.at("price", default: none) != none [ · #it.price]
  ]
]
