"""Stock-list CSV append."""

import csv
from pv_autolist.paths import STOCK_LIST_PATH, TITLE_TAGS_PATH
import json
import datetime

def update_stock_list(inventory_dict: dict) -> None:
      with open(TITLE_TAGS_PATH, 'r') as f:
            properties = json.load(f)

      brand = properties['brand']
      colour = properties['colour']
      today = datetime.date.today()

      row = {
            'Date Listed': f"{today.day}/{today.month}/{str(today.year)[2:]}",
            'SKU': str(inventory_dict['sku']),
            'Item Type': properties['type'],
            'Brand': brand[0] if isinstance(brand, list) else brand,
            'Colour': colour[0] if isinstance(colour, list) else colour,
            'Supplier': properties['supplier'],
            'Tax Method': 'V',
            'Price': properties['price'],
            'Barcode': int(inventory_dict['barcode']),
            'Shopify ID': int(inventory_dict['shopify_id']),
      }

      with open(STOCK_LIST_PATH, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(row.values())