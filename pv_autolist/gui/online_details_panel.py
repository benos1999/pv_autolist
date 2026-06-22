import csv
import json
import logging

import wx

from pv_autolist import images, labels, processing, shopify_client
from pv_autolist.config import LOCATION_CHOICES, LOCATION_IDS
from pv_autolist.inventory import update_stock_list
from pv_autolist.paths import (
    INPUT_DIR,
    STOCK_LIST_PATH,
    TITLE_TAGS_PATH,
)

logger = logging.getLogger(__name__)

VALID_EXTS = ('jpg', 'jpeg', 'png')
THUMB = 200


def sorted_inputs():
    paths = []
    for ext in VALID_EXTS:
        paths.extend(INPUT_DIR.glob(f"*.{ext}"))
        paths.extend(INPUT_DIR.glob(f"*.{ext.upper()}"))
    seen = set()
    uniq = []
    for p in sorted(paths, key=lambda q: q.name.lower()):
        if p in seen:
            continue
        seen.add(p)
        uniq.append(p)
    return uniq


class Slot:
    slots = ("label", "path", "original", "model", "hidden", "bmp", "container")

    def __init__(self, label, path, original, model):
        self.label = label
        self.path = path
        self.original = original
        self.model = model
        self.hidden = False
        self.bmp = None
        self.container = None


class OnlineDetailsPanel(wx.Panel):
    def __init__(self, parent, on_done):
        super().__init__(parent)
        self.on_done = on_done
        self._slots: list[Slot] = []

        self.title = wx.StaticText(self, label="")
        font = wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        self.title.SetFont(font)

        self.image_sizer = wx.BoxSizer(wx.HORIZONTAL)

        self.price = wx.TextCtrl(self, size=(200, -1))
        self.size = wx.ComboBox(self, -1, value='-',
            choices=['-', 'XS', 'S', 'M', 'L', 'XL', 'XXL', '3XL', '4XL'],
            style=wx.CB_READONLY)
        self.notes = wx.TextCtrl(self, size=(200, -1))
        self.era = wx.ComboBox(self, -1, value='-',
            choices=['-', 'Modern', 'Y2K', '90s', '80s'],
            style=wx.CB_READONLY)

        self.sku = wx.TextCtrl(self, size=(200, -1))
        self.supplier = wx.TextCtrl(self, size=(200, -1))
        self.stock_price = wx.TextCtrl(self, size=(200, -1))
        self.combo = wx.ComboBox(self, -1, value=LOCATION_CHOICES[0],
            choices=LOCATION_CHOICES, style=wx.CB_READONLY)

        self.post_button = wx.Button(self, label="Post")
        self.post_button.Bind(wx.EVT_BUTTON, self.on_post)

        left_sizer = wx.BoxSizer(wx.VERTICAL)
        for key, value in {"Price": self.price, "Size": self.size,
                           "Notes": self.notes, "Era": self.era,
                           "SKU": self.sku}.items():
            left_sizer.Add(wx.StaticText(self, label=key))
            left_sizer.Add(value, 0, wx.ALL, 10)

        right_sizer = wx.BoxSizer(wx.VERTICAL)
        for key, value in {"Supplier": self.supplier, "Location": self.combo,
                           "Cost": self.stock_price, "Post": self.post_button}.items():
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
        self.SetSize((1000, 800))
        self.SetPosition(wx.Point(0, 0))

    def populate(self):
        with open(TITLE_TAGS_PATH, 'r') as f:
            self.properties = json.load(f)
        self.title.SetLabel(self.properties['title'])

        with open(STOCK_LIST_PATH, newline='') as f:
            self.sl_d = list(csv.DictReader(f))[-1]

        result = processing.wait_for_completion()
        originals = sorted_inputs()

        self._slots = []
        if result.get("afront"):
            orig = originals[0] if len(originals) > 0 else None
            self._slots.append(Slot("afront", result["afront"], orig, "rembg"))
        if result.get("back"):
            orig = originals[1] if len(originals) > 1 else None
            self._slots.append( Slot("back", result["back"], orig, "rembg"))
        for i, p in enumerate(result.get("details", [])):
            idx = i + 2
            orig = originals[idx] if idx < len(originals) else None
            self._slots.append(Slot(f"detail_{i + 1:03d}", p, orig, None))

        self.render_slots()

        self.sku.SetValue(str(int(self.sl_d['SKU']) + 1))
        self.supplier.SetValue(self.sl_d['Supplier'])
        self.stock_price.SetValue(self.sl_d['Price'])

        self.Layout()

    def render_slots(self):
        self.image_sizer.Clear(delete_windows=True)
        for i, slot in enumerate(self._slots):
            container = wx.BoxSizer(wx.VERTICAL)
            slot.container = container

            slot.bmp = wx.StaticBitmap(self, wx.ID_ANY, self.thumbnail(slot))
            container.Add(slot.bmp, 0, wx.ALL, 5)

            label = wx.StaticText(self, label=f"{slot.label} ({slot.model or '—'})")
            container.Add(label, 0, wx.ALL, 2)

            rotate_btn = wx.Button(self, label="Rotate")
            rotate_btn.Bind(wx.EVT_BUTTON, lambda evt, idx=i: self.on_rotate(idx))
            container.Add(rotate_btn, 0, wx.ALL, 2)

            hide_btn = wx.Button(self, label="Hide" if not slot.hidden else "Unhide")
            hide_btn.Bind(wx.EVT_BUTTON, lambda evt, idx=i, b=hide_btn: self.on_toggle_hide(idx, b))
            container.Add(hide_btn, 0, wx.ALL, 2)

            if slot.label in ("afront", "back"):
                refresh_btn = wx.Button(self, label="Refresh")
                refresh_btn.Bind(wx.EVT_BUTTON, lambda evt, idx=i: self._on_refresh(idx))
                container.Add(refresh_btn, 0, wx.ALL, 2)

            self.image_sizer.Add(container, 0, wx.ALL, 5)
        self.Layout()

    def thumbnail(self, slot):
        wx_img = wx.Image(str(slot.path.resolve()), wx.BITMAP_TYPE_ANY).Rescale(THUMB, THUMB)
        if slot.hidden:
            wx_img = wx_img.ConvertToGreyscale()
        return wx.Bitmap(wx_img)

    def refresh_thumbnail(self, slot):
        if slot.bmp is not None:
            slot.bmp.SetBitmap(self.thumbnail(slot))

    def on_rotate(self, idx):
        slot = self._slots[idx]
        images.rotate_in_place(slot.path, 90)
        self.refresh_thumbnail(slot)

    def on_toggle_hide(self, idx, button):
        slot = self._slots[idx]
        slot.hidden = not slot.hidden
        button.SetLabel("Unhide" if slot.hidden else "Hide")
        self.refresh_thumbnail(slot)

    def on_refresh(self, idx):
        slot = self._slots[idx]
        if slot.original is None:
            logger.warning("No original image to refresh from for slot %s", slot.label)
            return
        out_name = slot.path.name
        try:
            images.cutout_photoroom(slot.original, out_name)
        except Exception:
            logger.exception("PhotoRoom refresh failed for %s", slot.label)
            return
        slot.model = "photoroom"
        self.render_slots()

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

        upload_paths = [s.path for s in self._slots if not s.hidden]

        shopify_client.create_product(image_paths=upload_paths)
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
