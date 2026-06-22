# Pure Vintage — Listing Automation & Management-Accounts Analysis

Two items in this repo: the desktop app that ran the listing and inventory side of a
vintage-clothing business, and a full-year analysis of the accounts that work produced. The first
built the data, which the accounts utilised for downstream analysis and inventory tracking. This README covers the system; the analysis has its own
report in /analysis.

---
## Summary

- **The app** - a wxPython desktop tool that turns photos plus a title into a live
  Shopify listing: background removal on the front/back images, tag extraction from the title, a printed
  barcode label, and an inventory row written to a stock list. Automated ETL scripts which are designed to run on cron jobs are also included.
- **The analysis** - the 2023/24 management accounts (£333,893 revenue) that tracks the
  margin from 81% at the merchandise level down to 6.6% net, ranks suppliers by return, and sizes
  the capital sitting in dead stock. Calculations are made in an Excel workbook and presented in REPORT.md.
- Both parts were used in the real business. The data is published with the owner's permission.

## Workflow

```
photos ──► image pipeline (rembg / crop) ──► tag extraction ──► Shopify product
                                                                     │
                          label print (win32) ◄── stock_list.csv ◄───┘
                                                        │
                                            orders sync ──► management accounts (xlsx)
```

Each listing begins as a set of raw photos and a typed title, and ends as a live Shopify product
with a printed barcode label and a new row in the stock list. The sections below follow one item
along that path, from the photos coming in to the sale landing back in the accounts. Underneath it is
a wxPython desktop app sitting on a small number of service modules, and it ran in production on
Windows.

### Starting a listing

The app is a single window that steps through a fixed sequence of pages: you pick what you are doing, enter the title, review the images and listing details, then post. A dictionary page opens to the side when a new shortcut needs adding. The pages return to the main window as each one finishes, and they pass the listing in progress to each other through a small JSON file.

### Preparing the photos

The original photos stay in `input/`, and the processed versions are written to `final_imgs/`, with specific filenames so that Shopify shows them in the right order. For online listings the first two photos have their background removed and are placed on a white square, and the rest are cropped to a square. Retail listings only get cropped. This work runs in the background so the window stays responsive, and a photo that fails background removal falls back to a plain crop rather than holding up the listing.

### Reading the title into tags

The typed title is turned into tags for brand, colour, type, feature, and size by matching words against a dictionary for each category. Anything the dictionaries do not recognise, including values typed in by hand, is collected and sent to the dictionary page to be resolved before the listing continues.

### Posting and recording it

When the listing is posted, the service modules do the outside work. One creates the Shopify product, one adds the row to the stock list, and one draws the barcode label and sends it to the printer. A successful post clears `input/` and `final_imgs/`, which is how the app knows the item is finished
and is ready for the next one.

### Back into the accounts

Two scripts in `books/` connect the running shop to the accounts. One pulls Shopify orders into per-channel sales files, and the other rebuilds the stock list from the live products. Between them they produce the data the analysis reads.

## Tech stack

Python · pandas · wxPython · Shopify Admin API · rembg/onnxruntime · PhotoRoom API · matplotlib · pywin32

## Repo map

```
pv_autolist/                     the desktop app (GUI + service modules)
|_  __main__.py                    activates Shopify, builds MainFrame, runs Main
|_  paths.py                       loads .env, auto-creates input/, final_imgs/, temp/
|_  config.py                      contains dictionaries with shopify location info
|_  shopify_client.py              functions for interacting with Shopify API, creating session and creating products
|_  tagging.py                     functions for extracting tags from title in extractor_panel.py
|_  inventory.py                   stock_list.csv append (update_stock_list)
|_  labels.py                      functions for creating and printing barcode labels (matplotlib/win32)
|_  images.py                      Image manipulation functions
|_  processing.py                  allows expensive functions to run in background
|_  .env.example                   template for Shopify + PhotoRoom credentials
|_  gui/
|   |_  main_frame.py                MainFrame(wx.Frame) — the wx.Simplebook with 6 panels
|   |_  selector_panel.py            selection of: Edit Credentials / Edit Dictionaries / List Online / List for Retail
|   |_  extractor_panel.py           title input + Extract → tag fields → Next
|   |_  details_panel.py             image preview + listing fields → Post
|   |_  online_details_panel.py      same shape + per-image Rotate/Hide/Refresh
|   |_  post_panel.py                RePrint + Next Item (gated by new photos in input/)
|   |_  dictionary_dialog.py         resolve unknown words / free-form dict editing
|_  dicts/                         per-category synonym JSONs + inter-panel state
|   |_  brands.json                  canonical-term + synonym dictionaries
|   |_  colors.json
|   |_  types.json 
|   |_  feature.json 
|   |_  sizes.json                 
|   |_  y2k*.json                    alternate dictionary set for womensweat
|   |_  title_tags.json              inter-panel listing state
|   |_  unknown_word.json            scratch for unresolved words
|_  input/                         raw photos staged for the current listing 
|_  final_imgs/                    processed photos uploaded to Shopify 
|_  temp/                          scratch for PhotoRoom intermediate files

books/                           order & stock-list reconciliation scripts
|_  orders_update.py               pulls Shopify orders into sales CSVs
|_  stock_list_update.py           rebuilds the stock list from live products on Shopify
|_  stock_list.csv                 the live stock list
|_  n_stock_list.csv               rebuilt stock-list output

analysis/                        the analysis (report + figures)
|_  REPORT.md                      the 2023/24 management-accounts write-up
|_  figures/                       charts referenced by the report (.png)

PV_Accounts_23_24.xlsx           the management-accounts workbook (analysis input)
requirements.txt                 pip dependencies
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
