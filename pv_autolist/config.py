"""Non-path configuration: API constants, location IDs, UI choices.

Filesystem paths live in paths.py (already created during the .env refactor).
Keep them there. This module is for everything else that's currently a magic
literal scattered through the code.

Should hold:

  SHOPIFY_API_VERSION = "2024-04"
      Currently inline at retail_lister.py:76 and the legacy
      online_lister.py:14.

  LOCATION_IDS: dict[str, int]
      The {"RS7": 71661912293, "GK4": 71661945061, ...} mapping that
      appears inline at retail_lister.PostPageFrame.on_post (~line 326)
      and again at online_lister.PostPageFrame.__init__ (~line 419).
      Plan §2 suggests pulling these from shopify.Location.find() once at
      startup and caching by name — if we go that route, this constant
      becomes a fallback or moves into shopify_client.

  SIZE_CHOICES, ERA_CHOICES, LOCATION_CHOICES: tuple[str, ...]
      Currently inline in wx.ComboBox(choices=[...]) constructors
      (retail_lister.py:272, 274, 279 and the online_lister equivalents).
      Centralising these means the GUI panels stop hardcoding business
      vocabulary.

  SIZE_NORMALISATION: dict[str, str]
      The huge "Extra Extra Small" → "XXS" dict at retail_lister.py:519-548
      (currently dead code — assigned, never read).

Do NOT put secrets here. SHOPIFY_CLIENT_ID / SHOPIFY_CLIENT_SECRET /
PHOTOROOM_API_KEY come from os.getenv() at the point of use, after
paths.py has loaded the .env.
"""
SHOPIFY_API_VERSION = "2024-04"
LOCATION_IDS = {
    "Warehouse": 119413604693
}
SIZE_CHOICES = ("-", "XS", "S", "M", "L", "XL", "XXL", "3XL", "4XL")
ERA_CHOICES = ("-", "Modern", "Y2K", "90s", "80s")
LOCATION_CHOICES = tuple(LOCATION_IDS.keys())

# Order-pull mappings. Keys are Shopify ids/source_names as returned by the
# Order API; values are the human labels written to the order CSVs and the
# xlsx PV Sales / Naughties Sales sheets.
PV_ORDER_LOCATIONS = {
    71661945061: "Shop",
    71661912293: "RS7",
    71661977829: "Portobello",
    71662010597: "Brick Lane",
    71687012581: "Naughties BL",
}
PV_ORDER_CHANNELS = {
    "web": "Website",
    "279941": "Etsy",
    "pos": "pos",
    "amazon": "Ebay",
}
NAUGHTIES_ORDER_LOCATIONS = {
    80462774594: "Warehouse",
    79519744322: "Portobello",
    80462807362: "Shop",
    97165312322: "Naughties BL",
}
NAUGHTIES_ORDER_CHANNELS = {
    "web": "Website",
    "3973493": "Etsy",
    "pos": "pos",
}
SIZE_NORMALISATION = {
    "Extra Extra Small": "XXS",
    "Extra Small": "XS",
    "Small": "S",
    "Medium": "M",
    "Large": "L",
    "Extra Large": "XL",
    "Extra Extra Large": "XXL",
    "3X Large": "3XL",
    "4X Large": "4XL"
}