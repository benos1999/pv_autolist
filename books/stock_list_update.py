# -*- coding: iso-8859-1 -*-

import shopify
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pv_autolist.paths import STOCK_LIST_PATH  # noqa: E402
from pv_autolist import shopify_client  # noqa: E402
from pv_autolist.tagging import extract_tags  # noqa: E402


shopify_client.get_session('pv')

try:
    products = shopify_client.get_all_resources(shopify.Product)
except:
    products = shopify_client.get_all_resources(shopify.Product)


headers = ['Date Listed','SKU','Item Type','Brand','Colour','Supplier','Tax Method','Price','Barcode','Shopify ID']
current_sl = pd.DataFrame(pd.read_csv(STOCK_LIST_PATH))[headers]
print(current_sl['SKU'].to_list)

for a in products:
    #Get product default variant
    b = a.variants[0]
    #Format date listed
    dates = a.created_at.split('T')[0].split('-')
    date_listed = dates[2]+'/'+dates[1]+'/'+dates[0]
    sku = str(b.sku)
    #Find fields from title
    props = extract_tags(a.title)

    color = props.get('colors', '')
    brand = props.get('brands', '')
    typee = props.get('types', '')
    #Find SKUs missing in stock list
    try:
        print(sku)

        if str(sku) in current_sl['SKU'].to_list():

            continue
        else:

            current_sl.loc[len(current_sl)] ={'Date Listed':date_listed,'SKU':sku,'Item Type':typee,'Brand':brand,'Colour':color,'Supplier':'','Tax Method':'V','Price':'','Barcode':str(b.barcode),'Shopify ID':str(a.id)}
            print('poop')
    except ValueError:
        continue


for c,index in zip(current_sl['Item Type'],current_sl['Item Type'].index):
    if type(c) == float:
            check_sku = current_sl.loc[index]['SKU']
            for a in products:

                if str(check_sku).replace(',','').replace('.00','') == a.variants[0].sku:
                    b = a.variants[0]
                    dates = a.created_at.split('T')[0].split('-')
                    date_listed = dates[2]+'/'+dates[1]+'/'+dates[0].replace('2020','20').replace('2021','21').replace('2022','22').replace('2023','23').replace('2024','24').replace('2025','25').replace('2026','26')
                    sku = str(b.sku)
                    props = extract_tags(a.title)

                    color = props.get('colors', '')
                    brand = props.get('brands', '')
                    typee = props.get('types', '')
                    if type(current_sl.loc[index]['Supplier']) == str:
                        supplier = current_sl.loc[index]['Supplier']
                    else:
                        supplier = ""
                    if type(current_sl.loc[index]['Price']) == str:
                        price = current_sl.loc[index]['Price']
                    else:
                        price = ""
                    current_sl.loc[index] = {'Date Listed':date_listed,'SKU':sku,'Item Type':typee,'Brand':brand,'Colour':color,'Supplier':'','Tax Method':'V','Price':'','Barcode':str(b.barcode),'Shopify ID':str(a.id)}
current_sl['SKU'] = current_sl['SKU'].replace(',','',regex=True).replace('.00','',regex=True)
print(current_sl)
current_sl['SKU'] = pd.to_numeric(current_sl['SKU'])
current_sl = current_sl.sort_values('SKU')

current_sl.drop_duplicates().to_csv(STOCK_LIST_PATH.with_name("stock_list_updated.csv"))
