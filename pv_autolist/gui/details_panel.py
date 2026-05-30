"""Retail flow page 2: image preview + listing details, then post."""

import csv
import json

import wx

from pv_autolist import labels, processing, shopify_client
from pv_autolist.config import LOCATION_CHOICES, LOCATION_IDS
from pv_autolist.inventory import update_stock_list
from pv_autolist.paths import STOCK_LIST_PATH, TITLE_TAGS_PATH

class RetailDetailsPanel(wx.Panel):
    def __init__(self, parent, on_done):
        super().__init__(parent)
        self.on_done = on_done

        self.title = wx.StaticText(self, label="")
        font = wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        self.title.SetFont(font)

        self.image_sizer = wx.BoxSizer(wx.HORIZONTAL)

        self.price = wx.TextCtrl(self, size=(200, -1))
        self.size = wx.ComboBox(self, -1, value='-', choices = ['-','XS', 'S', 'M', 'L', 'XL', 'XXL', '3XL','4XL'], style = wx.CB_READONLY)
        self.notes = wx.TextCtrl(self, size=(200, -1))
        self.era = wx.ComboBox(self, -1, value='-', choices = ['-','Modern', 'Y2K', '90s', '80s'], style = wx.CB_READONLY)

        self.sku = wx.TextCtrl(self, size=(200, -1))
        self.supplier = wx.TextCtrl(self, size=(200, -1))
        self.stock_price = wx.TextCtrl(self, size=(200, -1))
        self.combo = wx.ComboBox(self, -1, value=LOCATION_CHOICES[0], choices=LOCATION_CHOICES, style = wx.CB_READONLY)

        self.post_button = wx.Button(self, label="Post")
        self.post_button.Bind(wx.EVT_BUTTON, self.on_post)

        left_sizer = wx.BoxSizer(wx.VERTICAL)
        left_size_dict = {"Price":self.price, 
                          "Size":self.size, 
                          "Notes":self.notes, 
                          "Era":self.era, 
                          "SKU":self.sku}
        for key, value in left_size_dict.items():
            left_sizer.Add(wx.StaticText(self, label=key))
            left_sizer.Add(value, 0, wx.ALL, 10)

        right_sizer = wx.BoxSizer(wx.VERTICAL)
        right_sizer_dict = {"Supplier":self.supplier, 
                            "Location":self.combo, 
                            "Cost":self.stock_price, 
                            "Post":self.post_button}
        for key, value in right_sizer_dict.items():
            right_sizer.Add(wx.StaticText(self, label=key))
            right_sizer.Add(value, 0, wx.ALL, 10)

        top_sizer = wx.BoxSizer(wx.VERTICAL)
        top_sizer.Add(self.title, 0, wx.ALL, 10)
        top_sizer.Add(self.image_sizer, 0, wx.ALL, 10)

        bottom_sizer = wx.BoxSizer(wx.HORIZONTAL)
        bottom_sizer.Add(left_sizer, 0, wx.ALL, 10)
        bottom_sizer.Add(right_sizer, 0, wx.ALL, 10)

        self.sizer = wx.BoxSizer(wx.VERTICAL)
        self.sizer.Add(top_sizer, 0, wx.ALL, 10)
        self.sizer.Add(bottom_sizer, 0, wx.ALL, 10)

        self.SetSizer(self.sizer)
        self.SetSize((800,700))
        self.SetPosition(wx.Point(0, 0))

    def populate(self):
        with open(TITLE_TAGS_PATH, 'r') as f:
            self.properties = json.load(f)
        self.title.SetLabel(self.properties['title'])

        with open(STOCK_LIST_PATH, newline='') as f:
            self.sl_d = list(csv.DictReader(f))[-1]

        result = processing.wait_for_completion()
        self._image_paths = []
        for key in ("afront", "back"):
            if result.get(key):
                self._image_paths.append(result[key])
        self._image_paths.extend(result.get("details", []))

        self.image_sizer.Clear(delete_windows=True)
        for path in self._image_paths:
            wx_img = wx.Image(str(path.resolve()), wx.BITMAP_TYPE_ANY).Rescale(200, 200)
            bmp = wx.StaticBitmap(self, wx.ID_ANY, wx.Bitmap(wx_img))
            self.image_sizer.Add(bmp, 0, wx.ALL, 10)

        self.sku.SetValue(str(int(self.sl_d['SKU']) + 1))
        self.supplier.SetValue(self.sl_d['Supplier'])
        self.stock_price.SetValue(self.sl_d['Price'])

        self.Layout()

    def on_post(self, event):
        with open(TITLE_TAGS_PATH, 'r') as f:
            self.properties = json.load(f)

        self.properties['price'] = self.stock_price.GetValue() or "0.00"
        self.properties['supplier'] = self.supplier.GetValue()
        self.properties['cost'] = self.stock_price.GetValue()

        tags = []
        for field in ('brand', 'colour', 'feature', 'type'):
            value = self.properties[field]
            if isinstance(value, list):
                tags.extend(value)
            else:
                tags.append(value)
        self.properties['tags'] = tags

        self.properties['location'] = LOCATION_IDS[self.combo.GetValue()]
        self.properties['sku'] = self.sku.GetValue()
        self.properties['previous_id'] = self.sl_d['Shopify ID']
        self.properties['era'] = self.era.GetValue()
        self.properties['size'] = self.size.GetValue()
        self.properties['notes'] = self.notes.GetValue()

        with open(TITLE_TAGS_PATH, 'w') as f:
            json.dump(self.properties, f)

        final_price = "          " if self.properties['price'] == "0.00" else self.properties['price']

        shopify_client.create_product(image_paths=self._image_paths)
        ss_fields = shopify_client.set_inventory(location_id=self.properties['location'])

        labels.create_label(
            price=final_price,
            size=self.properties['size'],
            era=self.properties['era'],
            notes=self.properties['notes'],
            abarcode=str(ss_fields['barcode']),
            sku=str(ss_fields['sku']),
        )
        labels.print_label()

        update_stock_list(inventory_dict=ss_fields)

        self.on_done(None)
