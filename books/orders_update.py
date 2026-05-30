# -*- coding: iso-8859-1 -*-


import csv
import shopify
from datetime import datetime, timedelta, date
import datetime
import pandas as pd
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pv_autolist.paths import STOCK_LIST_PATH, ORDERS_DIR  # noqa: E402
from pv_autolist import shopify_client  # noqa: E402
from pv_autolist.config import (  # noqa: E402
    PV_ORDER_LOCATIONS, PV_ORDER_CHANNELS,
    NAUGHTIES_ORDER_LOCATIONS, NAUGHTIES_ORDER_CHANNELS,
)

df = pd.read_csv(STOCK_LIST_PATH)
df['SKU'] = df['SKU'].astype(str)
print(df)


shopify_client.get_session('pv')

# Calculate the date one week ago from today
start_date = (date.today() - timedelta(days=35)).strftime('%Y-%m-%d')
# Retrieve all orders from the last week
orders = shopify_client.get_all_resources(shopify.Order, created_at_min=start_date, status='any')
location_id = PV_ORDER_LOCATIONS
channels = PV_ORDER_CHANNELS
with open(ORDERS_DIR / "n_orders.csv", 'w', newline='') as n_csvfile:
    # Define the CSV file header — column order matches the xlsx
    # 'Naughties Sales' sheet, with the dedup ids appended at the end.
    fieldnames = ['Month', 'Date', 'Platform', 'Item Reference',
                  'Tax Method', 'Sales Price', 'Domestic or International?',
                  'Shopify Order ID', 'Shopify Line Item ID']
    n_writer = csv.DictWriter(n_csvfile, fieldnames=fieldnames)

    # Write the header row to the CSV file
    n_writer.writeheader()
    with open(ORDERS_DIR / "pv_orders.csv", 'w', newline='') as csvfile:
        # Same column order — matches the 'PV Sales' sheet.
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        # Write the header row to the CSV file
        writer.writeheader()

        # Loop through each order and extract the required information
        for order in orders:
            date_str = order.created_at  # Extract the order date as a string
            order_date = datetime.datetime.strptime(date_str, '%Y-%m-%dT%H:%M:%S%z').date()
            tdate = order_date.isoformat()
            month = f"{order_date.day} {order_date.strftime('%B')}"

            if order.source_name == "pos":
                source = location_id[order.location_id]  # Extract the fulfillment location
            else:
                source = channels[order.source_name]
            print(source)
            if "shipping_address" in order.attributes.values():
                shipping_country = order.shipping_address.country_code  # Extract the shipping country
            else:
                shipping_country = "GB"

            if shipping_country == "GB" or None:
                shipping = "Domestic"
            else:
                shipping = "International"

            skus = []
            line_prices = []
            line_ids = []
            for item in order.line_items:
                print([item.title,item.sku])
                if item.sku == None or item.sku=='':
                    skus.append(item.title)
                else:
                    skus.append(item.sku)

                line_prices.append(item.price)
                line_ids.append(item.id)
            actual_prices = []
            print(skus)
            for sku, price, line_id in zip(skus, line_prices, line_ids):
                if source == 'website':
                        continue

                try:
                    if df.loc[df['SKU'] == str(sku)]['Brand'].item() == 'Y2K' or source == 'Naughties BL':    #or str(sku[0]) == 'N':
                        print('Y2K item')
                        try:

                            n_writer.writerow({
                            'Month': month,
                            'Date': tdate,
                            'Platform': source,
                            'Item Reference': sku,
                            'Tax Method': 'V',
                            'Sales Price': str(float(order.total_price)*(float(price)/float(order.total_line_items_price))),
                            'Domestic or International?': shipping,
                            'Shopify Order ID': order.id,
                            'Shopify Line Item ID': line_id,
                                 })
                        except:

                            n_writer.writerow({
                            'Month': month,
                            'Date': tdate,
                            'Platform': source,
                            'Item Reference': sku,
                            'Tax Method': 'V',
                            'Sales Price': order.total_price,
                            'Domestic or International?': shipping,
                            'Shopify Order ID': order.id,
                            'Shopify Line Item ID': line_id,
                                })


                    else:
                        print('not N or Y2K')
                        try:

                            writer.writerow({
                                'Month': month,
                                'Date': tdate,
                                'Platform': source,
                                'Item Reference': sku,
                                'Tax Method': 'V',
                                'Sales Price': str(float(order.total_price)*(float(price)/float(order.total_line_items_price))),
                                'Domestic or International?': shipping,
                                'Shopify Order ID': order.id,
                                'Shopify Line Item ID': line_id,
                            })
                        except:

                            writer.writerow({
                                'Month': month,
                                'Date': tdate,
                                'Platform': source,
                                'Item Reference': sku,
                                'Tax Method': 'V',
                                'Sales Price': order.total_price,
                                'Domestic or International?': shipping,
                                'Shopify Order ID': order.id,
                                'Shopify Line Item ID': line_id,
                            })
                except ValueError:
                    if str(sku[0]) == 'N':
                        print('"N" detected')
                        try:

                            n_writer.writerow({
                            'Month': month,
                            'Date': tdate,
                            'Platform': source,
                            'Item Reference': sku,
                            'Tax Method': 'V',
                            'Sales Price': str(float(order.total_price)*(float(price)/float(order.total_line_items_price))),
                            'Domestic or International?': shipping,
                            'Shopify Order ID': order.id,
                            'Shopify Line Item ID': line_id,
                                 })
                        except:

                            n_writer.writerow({
                            'Month': month,
                            'Date': tdate,
                            'Platform': source,
                            'Item Reference': sku,
                            'Tax Method': 'V',
                            'Sales Price': order.total_price,
                            'Domestic or International?': shipping,
                            'Shopify Order ID': order.id,
                            'Shopify Line Item ID': line_id,
                                })

                    else:
                        print('')
                        try:

                                writer.writerow({
                                    'Month': month,
                                    'Date': tdate,
                                    'Platform': source,
                                    'Item Reference': sku,
                                    'Tax Method': 'V',
                                    'Sales Price': str(float(order.total_price)*(float(price)/float(order.total_line_items_price))),
                                    'Domestic or International?': shipping,
                                    'Shopify Order ID': order.id,
                                    'Shopify Line Item ID': line_id,
                                })
                        except:

                                writer.writerow({
                                    'Month': month,
                                    'Date': tdate,
                                    'Platform': source,
                                    'Item Reference': sku,
                                    'Tax Method': 'V',
                                    'Sales Price': order.total_price,
                                    'Domestic or International?': shipping,
                                    'Shopify Order ID': order.id,
                                    'Shopify Line Item ID': line_id,
                                    })
    shopify_client.get_session('naughties')

    start_date = (date.today() - timedelta(days=35)).strftime('%Y-%m-%d')
    # Retrieve all orders from the last week
    orders = shopify_client.get_all_resources(shopify.Order, created_at_min=start_date, status='any')
    location_id = NAUGHTIES_ORDER_LOCATIONS
    channels = NAUGHTIES_ORDER_CHANNELS


    # Create a CSV file to write the extracted data to


        # Loop through each order and extract the required information
    for order in orders:
            date_str = order.created_at  # Extract the order date as a string
            order_date = datetime.datetime.strptime(date_str, '%Y-%m-%dT%H:%M:%S%z').date()
            tdate = order_date.isoformat()
            month = f"{order_date.day} {order_date.strftime('%B')}"
           # print(order.location_id)

            if order.source_name == "pos":
                source = location_id[order.location_id]  # Extract the fulfillment location
            elif order.source_name == "web":
                source = channels[order.source_name]

            if "shipping_address" in order.attributes.values():
                shipping_country = order.shipping_address.country_code  # Extract the shipping country
            else:
                shipping_country = "GB"

            if shipping_country == "GB" or None:
                shipping = "Domestic"
            else:
                shipping = "International"

            skus = []
            line_prices = []
            line_ids = []
            for item in order.line_items:
                if item.sku == None:
                    skus.append(item.title)
                else:
                    skus.append(item.sku)

                line_prices.append(item.price)
                line_ids.append(item.id)
            actual_prices = []
            for sku, price, line_id in zip(skus, line_prices, line_ids):
                try:

                    n_writer.writerow({
                        'Month': month,
                        'Date': tdate,
                        'Platform': source,
                        'Item Reference': sku,
                        'Tax Method': 'V',
                        'Sales Price': str(float(order.total_price)*(float(price)/float(order.total_line_items_price))),
                        'Domestic or International?': shipping,
                        'Shopify Order ID': order.id,
                        'Shopify Line Item ID': line_id,
                    })
                except:

                    n_writer.writerow({
                        'Month': month,
                        'Date': tdate,
                        'Platform': source,
                        'Item Reference': sku,
                        'Tax Method': 'V',
                        'Sales Price': order.total_price,
                        'Domestic or International?': shipping,
                        'Shopify Order ID': order.id,
                        'Shopify Line Item ID': line_id,
                    })
