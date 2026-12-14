# procurement-tools

**Product research and procurement skills for Claude Code, with a particular focus on
technical specification conformance.**

The question this plugin is built around is not "where is it cheapest" but *does this
part actually meet the requirement*, and can you show your working. It takes a
purchase from a vague want — or a photograph — to a vendor-neutral spec, retrieves
manufacturer datasheets, resolves part numbers across regions, scores candidates
against the spec in a conformance matrix, and ends in a recommendation, a bill of
materials, or an RFQ package.

It is deliberately **marketplace-agnostic**. It never assumes a particular shop; the
marketplace-specific plugins listed below do that.

Part of the [danielrosehill Claude Code marketplace](https://github.com/danielrosehill/Claude-Code-Plugins).

```
/plugin marketplace add danielrosehill/Claude-Code-Plugins
/plugin install procurement-tools@danielrosehill
```

## Spec conformance is the through-line

Most buying advice optimises price against reviews. That works for commodities and
fails wherever a datasheet decides the outcome — where the wrong flange, voltage,
ingress rating or regional part suffix means the thing arrives and does not fit, does
not comply, or does not work.

So the spine of the plugin is a chain in which the **specification is the artefact** —
versioned, machine-checkable, and the thing every later step is judged against.
Requirement ids (`REQ-001`) and BOM line ids (`LINE-001`) thread through every
document, so a claim can always be traced back to where it came from.

| Skill | What it settles |
| --- | --- |
| `spec-as-code` | The requirement as a versioned, machine-checkable artefact rather than prose that drifts |
| `spec-sheet-retrieval` | The manufacturer's own datasheet, not a retailer's retyped summary of it |
| `accessory-fit` | Which mount, case, stand or adapter fits a product you own, from that product's datasheet |
| `product-identifiers` | Which UPC, EAN, JAN and MPN belong to the product, starting from a trading name or description |
| `part-number-equivalence` | Whether a part number sold in one region is the same thing as the one you specced |
| `spec-variants` | Parallel either/or bars — a budget spec and a premium spec for one purchase, versioned independently |
| `evaluation-matrix` | Candidate-by-requirement conformance, with unknowns recorded as unknown rather than guessed |
| `market-evaluator` | The ranked call after conformance: top three with price and sourcing, then best budget / overall / features |
| `procurement-report` | The dated deliverable — markdown plus PDF, never overwriting a predecessor, recorded in the workspace manifest |
| `technical-sourcing` | Sourcing where specifications decide the purchase and price is a constraint |
| `bom-build` | A multi-item list with quantities, alternates and rationale |
| `rfq-package` | That list turned into something a supplier can quote against |

Each is atomic and usable on its own — see [**Technical sourcing**](#technical-sourcing)
below for how they join, and [`docs/artefact-chain.md`](docs/artefact-chain.md) for the
file contract.

## Which plugin do I want?

This plugin is the **process** half of the buying stack: working out what the thing
is, what it has to do, which candidates qualify, and which one to buy. The plugins
below are the **place** half — how a given retailer's catalogue, language, currency,
tax treatment and stock data actually work.

| You are doing this | Use | Repo |
| --- | --- | --- |
| I don't know what this thing is called, or what to search for | **`procurement-tools`** → `define-spec` | this repo |
| Turning a want into a spec, then judging candidates against it | **`procurement-tools`** | this repo |
| Specifications decide the purchase, not price or reviews | **`procurement-tools`** → `technical-sourcing` | this repo |
| Chasing a manufacturer datasheet, or a part number across regions | **`procurement-tools`** → `spec-sheet-retrieval`, `part-number-equivalence` | this repo |
| A multi-item list going to suppliers for quotes | **`procurement-tools`** → `bom-build`, `rfq-package` | this repo |
| A budget option and a nicer-but-pricier option, both taken seriously | **`procurement-tools`** → `spec-variants` | this repo |
| The options are scored — now which should I actually buy | **`procurement-tools`** → `market-evaluator` | this repo |
| A folder for this decision inside a procurement repo I already have | **`procurement-tools`** → `workspace-folder` | this repo |
| Surveying a whole product category before choosing | **`procurement-tools`** → `mkt-*` | this repo |
| Planning a hardware build or rig | **`procurement-tools`** → `rig-*` | this repo |
| Finding who stocks it locally, at what price, in stock when | **`shopping`** | [`Claude-Shopping-Plugin`](https://github.com/danielrosehill/Claude-Shopping-Plugin) |
| Israeli retailers, Hebrew terms, Zap, ILS, parallel imports | **`israel-shopping`** | [`Claude-Israel-Shopping-Plugin`](https://github.com/danielrosehill/Claude-Israel-Shopping-Plugin) |
| Amazon listings, Prime-aware delivery dates, seller identity | **`amazon`** | [`Claude-Amazon-Plugin`](https://github.com/danielrosehill/Claude-Amazon-Plugin) |
| AliExpress in Israel — Choice, VAT and customs thresholds | **`aliexpress-shopper`** | [`Aliexpress-Shopper`](https://github.com/danielrosehill/Aliexpress-Shopper) |
| Assembling a full hardware build specification | **`hardware-spec-assembly`** | [`Claude-Hardware-Spec-Assembly-Plugin`](https://github.com/danielrosehill/Claude-Hardware-Spec-Assembly-Plugin) |
| Certifying something against a published standard | **`professional-development`** | [`spec-led-certification-plugin`](https://github.com/danielrosehill/spec-led-certification-plugin) |

The halves are designed to be installed together. Once a question narrows from "what
should I buy" to "how does *this shop* work", the `marketplace-handoff` skill routes it
out of here. The maintained roster of marketplace plugins lives in `shopping`'s
`marketplace-plugins` skill — kept in one place so it cannot go stale in two.

## Spec definition

The step before searching. You know roughly what you want but not what it is called,
so you cannot search for it yet — you may only have a photograph of one.

```
/procurement-tools:define-spec
```

Give it a description, a photo, a listing that is close but wrong, or a part number.
It produces two things:

- **`spec.md`** — a vendor-neutral capability specification. What the thing must do,
  its fit and interface constraints, and — importantly — what is *not* required, so
  that incidental details of the example you showed don't silently become filters.
- **`search-terms.md`** — the search vocabulary, grouped by register, with a bare
  `search-terms.txt` alongside it for pasting straight into a search box.

The vocabulary is grouped by register because register decides which half of the
market a search reaches. The same object has a consumer name, a trade name, and
often a spec code, and they return different catalogues at different prices. Each
term is annotated with what it skews toward, which marketplaces it works on, and
what noise to expect — including a **decoy terms** section for the strings that look
correct and return the wrong thing.

## What you get

### Primitives (always available once the plugin is installed)

**General-purchasing commands** (`/procurement-tools:*`):
- `define-spec` — turn a vague want (or a photograph) into a vendor-neutral spec **and** an annotated search vocabulary. See [Spec definition](#spec-definition).
- `intake` — build the per-purchase spec (`spec.md`)
- `research` — evaluate candidates against the spec
- `compare` — side-by-side comparison of 2–4 shortlisted products
- `evaluate` — quick one-off evaluation of a single product
- `recommend` — generate the final PDF recommendation report
- `recompare` — re-run the shortlist against the current spec
- `extract` — pull product data from screenshots, PDFs, and catalogs
- `market-check` — local vs international price realism with import costs
- `load-preferences` / `save-preferences` — standing preferences to/from the gateway memory server
- `apply-profile` — bias this purchase toward a named buyer archetype (BIFL, budget, minimalist, etc.)
- `update-spec` — targeted edit to `spec.md`
- `shop-setup` — configure the marketplaces, VPN egress and delivery addresses the price scanner uses

**Market-landscape commands** (`/procurement-tools:mkt-*`):
- `mkt-spec` — requirement envelope + survey scope (capability-framed, no candidates)
- `mkt-survey` — sweep the market and enumerate the field, breadth first
- `mkt-segment` — derive the segments and the axes the market actually varies along
- `mkt-matrix` — conformance matrix over the whole field, unknowns kept as unknowns
- `mkt-gaps` — unmet and over-served requirements, compromise axes, thin patches
- `mkt-report` — the landscape report (markdown + PDF)
- `mkt-refresh` — re-sweep later and report what changed

**Tech-procurement commands** (`/procurement-tools:rig-*`):
- `rig-setup` — initial hardware-planning interview
- `rig-profile` — document a specific machine's hardware
- `rig-analyze` — identify bottlenecks and upgrade opportunities
- `rig-compare` — compare specific components
- `rig-recommend` — generate upgrade recommendations
- `rig-estimate` — produce a formal cost estimate document

**Vendor-recommendations commands** (`/procurement-tools:rec-*`):
- `rec-onboard` — first-run preference capture (format + availability)
- `rec-more-like-this` — similar-item recommendations from a seed
- `rec-log-feedback` — record like / dislike on past recommendations and update the profile
- `rec-list` — surface recommendation history and feedback status
- `rec-opml-ingest` / `rec-reading-list-ingest` / `rec-watch-history-ingest` — bulk-seed preferences from exports

**Agents**:
- `manufacturer-research`, `price-comparison`, `product-extraction`, `review-aggregation`, `spec-verification` — research sub-agents for the general-purchasing flow
- `preference-curator`, `recommender` — recommendation-profile and suggestion sub-agents

### Skills

All model-invocable, so a subagent can reach for them mid-task.

**Technical-sourcing toolkit** — atomic and composable; each is usable alone, and they chain through shared file formats. See [Technical sourcing](#technical-sourcing).

- **`technical-sourcing`** — the meta skill. Sequences the ones below and says which steps this purchase can skip.
- **`spec-as-code`** — versioned `spec.yaml` with stable requirement ids.
- **`spec-variants`** — parallel either/or bars for one purchase (`spec-budget.yaml`, `spec-premium.yaml`), each versioned on its own axis, with a generated diff of what actually differs. Not needed for the ordinary one-spec case.
- **`spec-sheet-retrieval`** — the manufacturer's own documentation, with the document and revision behind every value.
- **`accessory-fit`** — pull the owned product's spec sheet, extract the fit set (envelope, weight, mounting interface, clearances, what is absent), turn it into a fit envelope with exclusion rules, and check accessory candidates against it.
- **`product-identifiers`** — from a trading name or description to verified UPC, EAN, JAN and MPN, by variant and market.
- **`part-number-equivalence`** — which part numbers name the same product across regions and brands, and which look identical and are not.
- **`evaluation-matrix`** — conformance checking against the spec: pass / fail / partial / unknown, never a score.
- **`market-evaluator`** — the ranking step the matrix refuses to do. Top three in order, each with product, price and sourcing, then best budget / best overall / best for features. Ranks only what clears every disqualifying requirement.
- **`bom-build`** — a shopping list written as requirements rather than products.
- **`rfq-package`** — a BOM projected onto a supplier request.

**Catalogue walk-through** — reading a printed B2B catalogue with a voice recorder running and a phone camera to hand.

- **`catalogue-walkthrough`** — dictation + page photos → `notes/items.yaml` (page, SKU, price, your comment, verdict, who it's for) → a notes PDF. Transcription, vision on each photo, and an agent joining them on page number and SKU. Scripts in `scripts/catalogue/`, PDF template in `template/catalogue-walkthrough/`. Worked example: [AI-Catalogue-Walkthrough](https://github.com/danielrosehill/AI-Catalogue-Walkthrough).
- **`catalogue-picks`** — one person's, room's or project's slice of a walk-through as a page-ordered read-out list; also finds a half-remembered item in the transcripts.

**Quote loop** — getting real quotes from sellers who have to be asked. See [Quote loop](#quote-loop).

- **`quote-loop`** — the orchestrator: research, shortlist, contact, check replies, follow up, compare, repeat until there's a good option.
- **`vendor-identification`** — the discovery step: who could supply this need (shops, importers, chains, specialists, local workshops for made-to-order jobs), as a ranked candidate table.
- **`seller-shortlist`**, **`contact-sellers`**, **`check-replies`**, **`quote-compare`** — its steps, each usable alone.
- **RFQ mode** for B2B vendors ("I'm looking for X in Israel"): **`spec-brief`**, **`reverse-image-search`**, **`find-contact-route`**, **`written-rfq`**, **`submit-contact-form`**, **`rfq-from-link`**, **`save-vendor-contacts`**.

**Everything else:**

- **`price-scan`** — model-invocable. Scans a shortlist of product URLs for current price, stock, shipping and landed cost across your configured marketplaces, from your own machine with the VPN exit set to the country each shop requires. Runs inside any purchase-research repo and writes results there. See [Price scanning](#price-scanning).
- **`workspace-folder`** — adds a purchase folder inside a procurement repo you already have, instead of a standalone repo. No `git init`, commits to the parent, registers itself in the parent's index, and writes the same `procurement.json` manifest a standalone repo gets. The sibling of `new-workspace`.
- **`procurement-report`** — the report step for every track. Reads whichever spec, conformance, research and pricing artefacts the workspace holds and writes `reports/<kind>-YYYY-MM-DD.{md,typ,pdf}`. Dated and never overwriting: a report is a claim about a market at a moment, and overwriting destroys the record of what you believed when you decided.
- **`/procurement-tools:new-workspace <name> [--variant=general-purchasing|market-landscape|tech-procurement|vendor-recommendations] [--local-only] [--public]`** — scaffolds a new workspace from one of four templates, personalises `CLAUDE.md` from `~/.claude/CLAUDE.md`, writes a `procurement.json` manifest with a stable id, and creates a **private** GitHub repo. Private is the default for every variant; a procurement workspace says what you plan to buy and what you will pay. Pass `--public` to override.

## Workspace identity

Every workspace — a standalone repo from `new-workspace`, or a folder inside a
parent repo from `workspace-folder` — carries `procurement.json` at its root with
a stable id:

```
PW-20260902-A1B2C3
```

The id is written once and never changes. Rename the directory, move it between
machines, promote a folder to its own repo: the id survives all of it. That is
what makes one scan enumerate every procurement exercise you have ever run.

```bash
S="${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py"

python3 "$S" init . --variant general-purchasing --title "Laser measure"
python3 "$S" add-report . --kind recommendation --path reports/recommendation-2026-09-02.md
python3 "$S" purchase . --product "Bosch GLM 165-27 C" --price 449 --currency ILS
python3 "$S" index ~/repos/github/logistics-procurement --format md
```

`index` is the seam for a later database — it emits JSON over a whole tree, and
because it scans the manifests directly it cannot go stale relative to them.
Status moves `open → decided → purchased | abandoned | superseded`, and the
schema refuses a `purchased` workspace that records nothing as bought.

## Technical sourcing

The half of purchasing where **conformity to a specification decides the buy** and
price is a constraint rather than the question. Most of the market fails the
requirements; the work is finding the ones that do not, and proving it.

```
/procurement-tools:define-spec ──▶ spec-as-code ──▶ evaluation-matrix ──▶ recommend
                                    spec.yaml        criteria.md           │
                                    REQ ids          conformance/*.json    │
                                    (or spec-*.yaml  matrix.md             │
                                     per variant)    market-evaluator      │
                                        ▼                ▲                 ▼
                                   bom-build ────────────┤            price-scan
                                   bom.yaml, LINE ids    │
                                        │                │
                                        ▼                │
                                   rfq-package           │
                                                         │
                spec-sheet-retrieval ────────────────────┤  evidence
                part-number-equivalence ─────────────────┘  which product is which
```

Every box is a separate skill. They are **atomic on purpose**: pulling one
datasheet, or settling whether a US and a European part number are the same
tool, is a complete task on its own and does not need the rest of the pipeline
dragged along. What makes them a toolkit rather than seven unrelated skills is
that they share file formats and join on ids that are never reused —
requirement ids (`REQ-001`) and BOM line ids (`LINE-001`) thread through every
artefact, so a claim can always be traced back to the document it came from.

Full file contract, join keys and validation gates:
**[`docs/artefact-chain.md`](docs/artefact-chain.md)**.

### Three rules the toolkit enforces

**Unknown beats plausible.** Every verdict is `pass`, `fail`, `partial` or
`unknown`, and `unknown` is a complete answer. A disqualifying requirement
cannot be settled on a retail listing, a review or an inference — the validator
*errors* on that rather than warning, because a plausible wrong `pass` is
indistinguishable from a verified one two steps later, and it propagates into a
shortlist and then into a purchase.

**Nothing is scored.** No weights, no totals, no winner column. A weighted total
needs weights the user has not given, and once a total exists it is the only
thing anyone reads — which buries the single `fail` that actually decides the
purchase. The matrix says what each candidate does and does not do;
`/procurement-tools:recommend` is where a recommendation gets written.

**Specs are versioned, requirements are retired rather than deleted.** Research
that never changes the spec has not learned anything, so the spec is expected to
move — but a conformance record written six weeks ago cites `REQ-004`, and if
`REQ-004` later means something else, that record silently becomes a false
statement about a product. Revisions are pinned in every record and stale ones
are reported as stale.

### The parts that fan out

`spec-sheet-retrieval` and `evaluation-matrix` write **one file per candidate**
rather than one shared table, which is what lets them run as concurrent
subagents without collisions. Launch them together in one message; the matrix is
assembled at read time by `spec_tools.py matrix`.

### Validation

```bash
python3 scripts/spec_tools.py validate-spec spec.yaml
python3 scripts/spec_tools.py criteria spec.yaml -o evaluation/criteria.md
python3 scripts/spec_tools.py validate-conformance evaluation/conformance/*.json --spec spec.yaml
python3 scripts/spec_tools.py matrix spec.yaml evaluation/conformance -o evaluation/matrix.md
python3 scripts/spec_tools.py validate-bom bom.yaml --spec spec.yaml
python3 scripts/spec_tools.py rfq bom.yaml --vendor "Name" --number RFQ-2026-001
```

The script validates and renders; it never judges whether a product meets a
requirement, because a script that guessed at that would launder a guess into a
table. Schemas in [`schema/`](schema), worked examples in [`examples/`](examples).

Tests: `python3 tests/test_spec_tools.py` (offline, synthetic fixtures).

### RFQs stop short of sending

`rfq-package` builds the document and nothing else. The JSON it emits conforms
exactly to the input schema of
[`dsrholdings-accounting`](https://github.com/danielrosehill/dsrholdings-accounting-plugin),
which renders the branded PDF and sends it — that plugin owns supplier
correspondence, and emailing a supplier gets confirmed each time rather than
inherited from a previous approval. For an informal request, the JSON plus a
pasteable plain-text rendering is the deliverable.

## Price scanning

Research tells you *what* to buy. This tells you *what it costs to get it here, now*.

```bash
python3 scripts/price_scan.py --check-egress    # where am I exiting from?
python3 scripts/price_scan.py --address storrs  # price the shortlist
```

The `price-scan` skill drives it, so in practice you just ask for a price scan while sitting in the purchase repo.

### Egress is the whole design

Marketplace prices, stock and shipping quotes are geo-dependent, and a fetch from the wrong country returns real-looking numbers for the wrong market with nothing on the page to signal it. So:

- **Everything egresses from your own machine**, carrying whatever exit your VPN is currently set to. Cloud fetchers (`WebSearch`, `WebFetch`, Tavily, gateway-side fetch) are explicitly barred from sourcing a price — they leave from somewhere else. They remain fine for *finding* candidates.
- Each marketplace declares `requires_geo`. The scanner groups candidates by required exit and **flips the VPN once per country**, not once per candidate — with a kill-switch on, every flip drops connectivity briefly.
- The VPN client is used to *set* the exit; an independent IP lookup is used to *confirm* it. Neither is trusted alone: a client can report "connected" before routes settle, and a location label like `Montreal - Expo 67` doesn't name a country.

### Swapping VPN client

`scripts/vpn_control.py` is the fork point, and it's config-driven rather than code-driven. Windscribe is the reference implementation because it's what the author runs; `mullvad`, `nordvpn` and `protonvpn` command sets are built in too. Anything else needs no code change — declare its command lines in `marketplaces.yaml`:

```yaml
vpn:
  provider: custom
  commands:
    status:  ["myvpn", "status"]
    connect: ["myvpn", "connect", "{location}"]
  locations: { US: "united-states", IL: "israel" }
```

Set `auto_switch: false` to have the scanner stop and print the command instead of changing your connection, or `provider: none` to manage the VPN entirely by hand.

### Public plugin, private config

The plugin is public. Your delivery addresses, account details and VPN setup are not, so they live **outside any repo**, in the plugin data directory (`$CLAUDE_USER_DATA/procurement-tools/` → `$XDG_DATA_HOME/claude-plugins/procurement-tools/` → `~/.local/share/claude-plugins/procurement-tools/`):

| File | Scope | Lives in |
|---|---|---|
| `marketplaces.yaml` | Which shops, which exits, tax rules | Plugin data dir (private) |
| `addresses.yaml` | Destinations, tax rates, deadlines, delivery quirks | Plugin data dir (private) |
| `price-watchlist.yaml` | The shortlist for one purchase | The purchase repo (committed) |
| `data/price-scans/` | Scan reports + `price-history.csv` | The purchase repo (committed) |

Documented examples for all three are in [`examples/`](examples/). Run `/procurement-tools:shop-setup` to generate the private pair by interview.

### What it refuses to do

Amazon and Newegg both sit behind bot protection, so `blocked` is a routine outcome of scripted fetching rather than a defect. The scanner never fills a gap with a guess: unresolved candidates come back with a status (`blocked`, `no_price`, `not_found`, `error`, `skipped_wrong_geo`) and a null price, listed under "Needs a browser" in the report for a `claude-in-chrome` pass in your real, logged-in session on the same exit. Landed costs state their assumptions — unknown shipping counted as zero *and said to be*, unconfirmed tax rates labelled unconfirmed.

Exit codes: `0` everything priced, `1` needs a browser pass (report still written), `2` config or watchlist missing, `3` PyYAML missing.

Tests: `python3 tests/test_price_scan.py` (offline, synthetic fixtures).

## Quote loop

For purchases where the real price, stock, condition and delivery are only known once a seller confirms them in writing: local shops, importers, specialists. It also screens the sellers: how a seller answers a pre-sale question is a cheap preview of its after-sale service, which matters most where returns are hard.

It absorbs `israel-shopping`'s `ask-store` skill: the Hebrew template, channel order and grading rubric now live here, in `locales/israel.json` and the skills below.

| Skill | Does |
|---|---|
| `quote-loop` | Orchestrator. Research (`vendor-identification`) → shortlist (dedupe) → contact → check replies → follow up → compare, repeated until there's a good option the user approves. Updates the user only when a seller answers or the best option changes. Stops when the user picks; ordering is always theirs. |
| `vendor-identification` | Discovery, vendor-first: frames the need as local search vocabulary (category nouns, brands, the trade that makes it), excludes everyone in the contact log, then fans out in parallel over the locale's channels (site-restricted web search with a commercial word, aggregators and chains, business directories, brand → official importer, maps for showrooms and workshops). Returns a ranked candidate table with reputation signals, contacts and provenance for `seller-shortlist`. For a known model's retail listings, the locale's product finder (Israel: `israel-shopping:find-product`) is the better tool. |
| `seller-shortlist` | Reputable sellers only (manufacturer or official importer, chains, established specialists with company details); drops aggregator storefronts, dropshippers, used-only sellers and the user's exclusions; dedupes against the contact log by operator, so sister brands count once; hands off to the locale's reputation skill. |
| `contact-sellers` | First contact in the local language: recommendation, then stock, price, delivery, condition (new and sealed) and fit. Varied wording per seller (bulk copy-paste gets WhatsApp accounts banned). Attaches the workspace's `first_contact` reference media for made-to-order, workshop or "recommend me" enquiries (not for a plain stock or price check). Logged at send time with the message or thread ID. Drafts for approval unless the user asked or the overlay says otherwise. |
| `check-replies` | One pass over every channel: messaging app, email threads plus replies from new addresses, voicemail-to-email. Answers from the spec, sends `on_request` reference media as a quoted reply when a seller asks for a photo, drawing or measurements, never commits to an order. Chases once. Grades responsiveness, knowledge 1–5, straightness, tone, verdict. |
| `spec-brief` | One-page requirements sheet a supplier can price in a minute: SKU or product link if known, else ranked must-haves with numbers (deal-breaker first), an explicit "not needed" line, quantity, delivery city and deadline, private/business buyer. Plus a ≤6-line local-language block that every message is cut from. Principle: the more specific (SKU > link > numbers > words), the better the replies. |
| `written-rfq` | Short quote request by email for B2B vendors: one line of context, the spec block or SKU, one ask (price incl. VAT delivered + lead time). Under ~80 words, no questionnaire; other facts go in a one-line follow-up to vendors worth pursuing. Right-to-left HTML for Hebrew (dir=rtl blocks, LTR spans for numbers/SKUs/phones), overlay CC, doubtful addresses backed by the site form in the same pass, bounce check. |
| `find-contact-route` | `scripts/contact_route.py` reads the vendor's own site (contact/about/terms pages, legacy windows-1255 decoding) for emails, WhatsApp, phones and forms; grades each route A–D (own domain → free mail on site → repaired / near-duplicate / third-party → guessed) and escalates through browser, search and an optional email-finder. Flags the same operator under two brands. |
| `submit-contact-form` | Quote request through the vendor's website in a real browser: product-page enquiry form first, then contact form, then quote cart. Summary in the name field when there's no message field; consent boxes (privacy vs marketing) only with the user's per-form yes; success means a thank-you page or message, not a JS alert. |
| `rfq-from-link` | The user drops links or phone screenshots mid-search; each becomes a complete job: read product, SKU and price, dedupe, one-line fit check, product-specific RFQ, form backup, contact saved, logged. |
| `render-mockups` | Render the want as AI product mockups (fal.ai nano-banana), label parts and dimensions in the local language and English, build an A4 PDF for suppliers, then reverse-search the clean render to find real products and local sellers. Scripts `render_mockups.py`, `annotate_mockups.py`. |
| `reverse-image-search` | Photo or AI render → model/SKU, trade name, local-language term variants (primary marked) and first local sellers via Google Lens (hl/gl biased), Bing Visual Search and Yandex. Crops and says so before uploading. Localises by adding one local-language word (e.g. מחיר) to the Lens query instead of filtering by domain. |
| `save-vendor-contacts` | Every vendor contacted becomes a deduped business card in the user's address book (overlay `contacts` tools): phones, email, website, product page, address, and a note with the ask, the quote and the status, updated as replies arrive. |
| `quote-request-sheet` | Renders the spec brief as a one-page quote request PDF (Typst template in `template/quote-request/`, Hebrew RTL and English LTR examples) to attach to a short email: lighter than a formal RFQ, clearer than requirements in the body. Sender details come from the overlay's `sender` block. |
| `offers-digest` | Current-state digest of a quote round: every reply (attachments too) normalised to VAT-inclusive delivered prices, fit-tested against the spec's dimensions with arithmetic, closed/declined and list-price rows, the cheapest compliant offer vs the best fit, and the one open fact per vendor. Writes `docs/offers-digest.md`. |
| `quote-compare` | Ranks confirmed offers on total delivered price, warranty, condition, lead time, seller verdict and constraint fit; names the best option and what's still unconfirmed. |

**Locale profiles** (`locales/<locale>.json`): channel order, language, business days and hours, search idiom, vendor-discovery channels (`vendor_identification`: query and commercial-word ladder, aggregators, chains, directories, trade nouns, importer lookup, warnings), reputation skill, message templates and cultural notes. Ships `israel` (WhatsApp first, Hebrew, Sun–Thu plus Friday mornings, `<item> site:il מחיר`, `israel-shopping:store-reputation`) and `default`. Add a locale by copying `default.json`.

**Contact log**: [`template/quote-loop/contact-log.md`](template/quote-loop/contact-log.md), copied to `docs/sellers-contacted.md` in the purchase workspace. The log is the user's data and lives with the purchase, not in plugin data.

**Reference media**: the purchase workspace declares photos, drawings or measurements of the user's setup in the contact log's `## Reference media` table, one row per file: workspace-relative path, a one-line caption in the local language, and `send_when` (`on_request`, `first_contact`, or both). The files stay in the workspace. `check-replies` sends `on_request` entries when a seller asks (phrases in the locale's `media_request_phrases`); `contact-sellers` attaches `first_contact` entries where fit matters. Sending needs `messaging.send_media` in the overlay (most messaging tools take a URL, so a file is staged to a short-lived URL, sent, then the staged copy deleted); email sends it as an attachment. Without `send_media` the setup is described in words. Reference photos may show a home interior: they go only to sellers in an active enquiry, never to group chats or broadcasts.

### User overlay

Private settings live outside any repo, at
`${CLAUDE_USER_DATA:-${XDG_DATA_HOME:-$HOME/.local/share}/claude-plugins}/procurement-tools/config.json`, in a `quote_loop` section. Every key is optional; without the file the skills draft instead of sending, ask you to forward replies, and use the default constraints. Example: [`examples/config/quote-loop.config.example.json`](examples/config/quote-loop.config.example.json).

| Key | Type | Meaning |
|---|---|---|
| `callback_phone` | string | Number given to sellers for callbacks. |
| `default_locale` | string | Locale profile name (`israel`, `default`, ...). |
| `contact_log_path` | string | Log path relative to the purchase workspace. Default `docs/sellers-contacted.md`. |
| `messaging.app` | string | e.g. `whatsapp`. |
| `messaging.read_tool` / `messaging.send_tool` | string | Your messaging tools, e.g. a WAHA-backed WhatsApp MCP's get-messages and send-message tools. |
| `messaging.send_media.stage_command` / `unstage_command` | string | Turns a local file into a short-lived URL (prints JSON with `url`), and deletes it after the send. |
| `messaging.send_media.tool` / `call_via` | string | Media-send tool, e.g. a WAHA HTTP tool, and its proxy if any. |
| `messaging.send_media.method` / `path` / `body` | string / object | Request shape. WAHA: `POST /api/sendImage` with `{session, chatId, file: {mimetype, filename, url}, caption, reply_to}`; `chatId` is the real chat ID, not an alias. |
| `messaging.send_media.notes` | string | Rules to apply on every media send. |
| `messaging.call_via` | string or null | Proxy tool when the tools are reached indirectly (e.g. an MCP gateway's `call_tool`). |
| `email.account` | string | Label for the mailbox used. |
| `email.search_tool` / `email.thread_tool` / `email.send_tool` | string | Your email search, batch thread read and send tools (e.g. a Gmail MCP). |
| `email.call_via` | string or null | As `messaging.call_via`. |
| `voicemail.email_query` | string | Mail search query that finds voicemail-to-email messages. Omit the block if you have none. |
| `sender.<lang>` | object | `{name, phone, email}` printed on quote request sheets and used on vendor forms, per language (e.g. `he`, `en`). |
| `sender.<profile>.<lang>` / `sender.<profile>.use_when` | object / string | Extra sender profiles, e.g. `shared` for a household buying together: its joint email goes on forms and sheets when `use_when` matches the purchase. |
| `email.cc` | string[] | Addresses copied on every written RFQ (e.g. a partner). |
| `email.from_name` / `email.include_signature` / `email.format` | string / bool / string | Sender display name; whether to append the mailbox signature; `html` for right-to-left languages. |
| `contacts.search_tool` / `create_tool` / `get_tool` / `update_tool` / `call_via` / `book` | string | Address-book tools for `save-vendor-contacts`. |
| `email_finder.tool` | string or null | Optional domain email finder (e.g. Hunter.io) for `find-contact-route`. |
| `browser.tool` | string | Real browser for forms, local Google and reverse image search. |
| `excluded_sellers` | string[] | Sellers never to shortlist (matched on brand, operator and domain). |
| `default_constraints.reputable_only` | bool | Default `true`. |
| `default_constraints.new_only` | bool | Default `true`: new and sealed only, no display or outlet stock. |
| `send_without_review` | bool | Default `false`: show drafts first. `true`: asking for contact or a reply check is the approval. |

## Pattern

Primitives live in the plugin → globally available from any cwd.
Workspace scaffolds are provisioned as **data** → no `.claude/` tree inside provisioned workspaces.
Plugin updates never touch your workspace data.

See [PLAN.md in Claude-Workspace-Reshaping-190426](https://github.com/danielrosehill/Claude-Workspace-Reshaping-190426) for the full pattern spec this plugin follows.

## Variants

- `general-purchasing` (default) — one-purchase-per-repo workflow with spec, buyer profiles, research, and PDF report.
- `market-landscape` — spec-driven survey of a market: what exists that meets a requirement, how the market divides, where the gaps are. Deliberately produces no ranking. Defaults to private.
- `tech-procurement` — hardware rig planning: profile existing machines, analyse bottlenecks, recommend components, produce a formal cost estimate.
- `vendor-recommendations` — ongoing content/vendor recommendation workspace: learns preferences over time, generates similar-item suggestions, tracks feedback.

### Landscape vs purchase

The first two variants point in opposite directions, and picking the wrong one means redoing the work:

| | `market-landscape` | `general-purchasing` |
|---|---|---|
| Starts from | a spec / capability need | a thing you've decided to buy |
| Question | what's out there that meets this? | which of these should I get? |
| Output | a survey of the field + gaps | a ranked recommendation + PDF |
| Ranking | deliberately avoided | the whole point |
| Lifespan | durable, periodically refreshed | disposable, closed at purchase |

They chain: survey the market once, then spin up a purchase repo per actual buy. The landscape repo stays as the standing map and gets `mkt-refresh`ed when the market moves.

A landscape survey can legitimately conclude **"this doesn't exist yet"** — that's a complete answer, and the variant is built to report it as the headline rather than soften it into a nearest-fit suggestion. Buyer profiles are deliberately unavailable here: biasing a survey defeats its purpose. Apply one later, in the purchase repo.

## Install

Via the danielrosehill marketplace:

```
/plugin marketplace add danielrosehill/Claude-Code-Plugins
/plugin install procurement-tools@danielrosehill
```

## Complementary plugins

- [`freight-vol-calculator`](https://github.com/danielrosehill/Freight-Vol-Calculator): Freight volume arithmetic from a product's external dimensions — retrieves and cross-checks dimensions from a supplier…
- [`hardware-id-annotation`](https://github.com/danielrosehill/Claude-Hardware-ID-Annotation-Plugin): Identify and annotate hardware components from photos — circuit boards, motherboards, ICs — with overlays, datasheet…
- [`hardware-spec-assembly`](https://github.com/danielrosehill/Claude-Hardware-Spec-Assembly-Plugin): Define hardware project BOMs with ESP32-first focus — onboarding captures location/vendors/on-hand gear, then skills…

## License

MIT.
