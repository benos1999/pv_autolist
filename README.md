# Pure Vintage — Listing Automation & Management-Accounts Analysis

Two things live in this repo: the desktop app that ran the listing and inventory side of a
vintage-clothing business, and a full-year analysis of the accounts that work produced. One
built the data, the other reads it back. This README covers the system; the analysis has its own
write-up.

---

## TL;DR

- **The app** — a wxPython desktop tool that turns a few photos plus a typed title into a live
  Shopify listing: background removal on the lead shots, tag extraction from the title, a printed
  barcode label, and an inventory row written to a stock list.
- **The analysis** — a line-item study of the 2023/24 accounts (£333,893 revenue) that tracks the
  margin from 81% at the merchandise level down to 6.6% net, ranks suppliers by return, and sizes
  the capital sitting in dead stock.
- Both halves ran in the real business. The data is published with the owner's permission.

## The analysis

The system below generated a year of sales and stock data; the analysis reads it back.

- **[analysis/REPORT.md](analysis/REPORT.md)** — the written case study, followed by an engineering
  self-review of the system that produced the numbers. Start here.
- **[analysis/analysis.ipynb](analysis/analysis.ipynb)** — the working: pandas and charts, runs top
  to bottom.

The most useful chart is the supplier quadrant — sell-through against return on cost, which is the
chart you actually buy from:

![Supplier quadrant](analysis/figures/08_supplier_quadrant.png)

## How the system fits together

```
photos ──► image pipeline (rembg / crop) ──► tag extraction ──► Shopify product
                                                                     │
                          label print (win32) ◄── stock_list.csv ◄───┘
                                                        │
                                            orders sync ──► management accounts (xlsx)
```

A listing starts as raw photos and a typed title and ends as a live Shopify product, a printed
barcode label, and a row in the stock list. A separate reconciliation step pulls Shopify orders
back into the accounts workbook — which is the file the analysis half then reads. The whole thing is
a wxPython desktop app over a handful of service modules, and it ran in production on Windows.

### The desktop app (`pv_autolist/`)

The UI is a `wx.Simplebook` of six panels driven through one flow: selector → extractor → details →
post, with a dictionary dialog branched off the extractor. Every panel takes `(parent, on_done)`;
the panel fires the callback on its terminal button and `MainFrame` uses that to switch pages.

Because the Simplebook builds every panel at startup, panel `__init__` does no I/O — heavy work
(image processing, reading the tag state, rendering thumbnails) happens in a `populate()` method
called when the page is shown, and `populate()` is idempotent so the user can loop back. Panels pass
state to each other through `dicts/title_tags.json`, written when tags are extracted and rewritten
at post time; it's a stand-in for a typed `ListingState` object (see the audit).

### Image pipeline (`images.py` + `processing.py`)

Originals stay in `input/`; processed outputs land in `final_imgs/` named so Shopify orders them by
filename. Online listings send the first two shots through a rembg (`u2net`) cutout composited onto
a padded white square, and centre-crop the rest; retail listings centre-crop everything. If the
cutout throws, that image falls back to a plain crop rather than failing the listing.

Processing runs on a daemon thread (`kick_off` / `wait_for_completion`), one job in flight at a time
to match the single-track flow, so the extractor stays responsive while rembg works. Output is
capped at 2048px — Shopify embeds the image bytes inline in the create POST and resets the
connection above that.

### Tagging (`tagging.py`)

A typed title becomes structured tags (brand, colour, type, feature, size) via per-category synonym
dictionaries. Unknown-word detection reads what's actually in the property boxes — including values
the user added by hand — and any value not matching a canonical term or synonym is queued into the
dictionary dialog to be resolved before the listing advances.

### Service layer (`shopify_client.py`, `inventory.py`, `labels.py`)

`shopify_client` owns the Shopify session and product creation; `inventory` appends the stock-list
row; `labels` renders a barcode label with matplotlib and prints it through win32. A few production
constraints are load-bearing here and easy to undo by accident:

- Keep the 2048px image cap — inline POST bytes above it trigger `WinError 10054`.
- Coerce the Shopify product ID through `int()` before writing the CSV; the SDK can stringify it
  with embedded commas that the CSV writer then splits into extra columns.
- Unwrap list-valued tag fields (brand, colour) before writing the row.
- A successful post clears both `input/` and `final_imgs/`; the post panel's "next item" gate
  depends on `input/` being empty.

### Reconciliation scripts (`books/`)

`orders_update.py` pulls Shopify orders into per-channel sales CSVs that feed the accounts workbook,
and `stock_list_update.py` rebuilds the stock list from live products. These are the bridge between
the system and the analysis half — they turn the running shop into the dataset the report studies.

## Tech stack

Python · pandas · wxPython · Shopify Admin API · rembg/onnxruntime · PhotoRoom API · matplotlib · pywin32

## Repo map

```
pv_autolist/             the desktop app (GUI + service modules)
books/                   order & stock-list reconciliation scripts
analysis/                the analysis (notebook + report + figures)
PV_Accounts_23_24.xlsx   the management-accounts workbook (analysis input)
```

## Running it

The app is Windows-only and expects live Shopify and PhotoRoom credentials, so this is closer to
"how it ran" than clone-and-go. The analysis runs on its own with no credentials.

- **Requirements:** Windows, Python 3, `pip install -r requirements.txt`.
- **Secrets:** copy `pv_autolist/.env.example` to `.env` and fill in the Shopify + PhotoRoom keys.
- **Launch the app:** `python -m pv_autolist` from the project root.
- **Run just the analysis:** open `analysis/analysis.ipynb` — no credentials needed.

## Notes

Real business data, published with the owner's permission. The app was built for and used in
production, not as a demo.
