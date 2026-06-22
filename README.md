# Pure Vintage — Listing Automation & Management-Accounts Analysis

Two items in this repo: the desktop app that ran the listing and inventory side of a
vintage-clothing business, and a full-year analysis of the accounts that work produced. The first
built the data, which the accounts utilised for downstream analysis and inventory tracking. This README covers the system; the analysis has its own
report in /analysis.

---
## Summary

- **The app** - a wxPython desktop tool that turns photos plus a typed title into a live
  Shopify listing: background removal on the lead shots, tag extraction from the title, a printed
  barcode label, and an inventory row written to a stock list. Automated ETL scripts which are designed to run on cron jobs are also included.
- **The analysis** - the 2023/24 management accounts (£333,893 revenue) that tracks the
  margin from 81% at the merchandise level down to 6.6% net, ranks suppliers by return, and sizes
  the capital sitting in dead stock. Calculations are made in an Excel workbook and presented in REPORT.md.
- Both parts were used in the real business. The data is published with the owner's permission.

## How the system fits together

```
photos ──► image pipeline (rembg / crop) ──► tag extraction ──► Shopify product
                                                                     │
                          label print (win32) ◄── stock_list.csv ◄───┘
                                                        │
                                            orders sync ──► management accounts (xlsx)
```

A listing starts as raw photos and a typed title and ends as a live Shopify product, a printed
barcode label, and a row in the stock list. A separate step pulls Shopify orders
back into the accounts workbook, which is the file the analysis then reads. The whole thing is
a wxPython desktop app over a handful of service modules, and it ran in production on Windows.

### The desktop app (`pv_autolist/`)

The GUI is a `wx.Simplebook` of six panels running in one flow: selector → extractor → details →
post, with a dictionary dialog branching off the extractor for adding shortcuts. Each panel takes
`(parent, on_done)` and fires that callback when its final button is pressed, which is how
`MainFrame` decides what page to show next.

Every panel is built at startup, so none of them touch files in `__init__`. The heavy work -
processing images, reading tags, drawing thumbnails - happens in a `populate()` method that runs
when the page opens, and it can be re-run safely if the user loops back. Panels share state through
`dicts/title_tags.json`, written at extract time and rewritten at post. It is a stand-in for a
proper `ListingState` object (see the audit).

### Image pipeline (`images.py` + `processing.py`)

Original photos stay in `input/`; processed versions go to `final_imgs/`, named so Shopify orders
them correctly by filename. For online listings the first two shots get a rembg (`u2net`) cutout on
a padded white square and the rest are centre-cropped; retail listings are just centre-cropped. If a
cutout fails, that image falls back to a plain crop rather than breaking the listing.

Processing runs on a background thread (`kick_off` / `wait_for_completion`), one job at a time, so
the UI stays responsive while rembg works. Images are capped at 2048px - Shopify embeds the bytes
directly in the create request and drops the connection above that.

### Tagging (`tagging.py`)

A typed title is turned into structured tags (brand, colour, type, feature, size) using per-category
synonym dictionaries. Anything in the tag boxes that doesn't match a known term or synonym -
including values the user typed in by hand - is flagged and sent to the dictionary dialog to be
resolved before the listing can move on.

### Service layer (`shopify_client.py`, `inventory.py`, `labels.py`)

`shopify_client` handles the Shopify session and product creation, `inventory` appends the
stock-list row, and `labels` draws a barcode label with matplotlib and prints it through win32. A
few things here are easy to break by accident:

- Keep the 2048px image cap - larger inline bytes trigger `WinError 10054`.
- Pass the Shopify product ID through `int()` before writing the CSV, or commas in the stringified
  ID split it across extra columns.
- Unwrap list-valued tags (brand, colour) before writing the row.
- A successful post clears `input/` and `final_imgs/`; the post panel's "next item" button relies
  on `input/` being empty.

### Reconciliation scripts (`books/`)

`orders_update.py` pulls Shopify orders into per-channel sales CSVs for the accounts workbook, and
`stock_list_update.py` rebuilds the stock list from live products. These are the link between the
app and the analysis - they turn the running shop into the data the report uses.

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
