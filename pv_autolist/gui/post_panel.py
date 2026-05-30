"""Page 3: confirm + RePrint + Next-Item, after the listing has been posted.

Next Item is gated by a 1-second timer that polls INPUT_DIR — the button
stays disabled until the user has dropped new photos in for the next listing.
On a successful post, shopify_client.set_inventory clears both INPUT_DIR
and FINAL_IMGS_DIR, so the gate starts the panel "empty".
"""

import logging

import wx

from pv_autolist import labels
from pv_autolist.paths import INPUT_DIR

logger = logging.getLogger(__name__)

_VALID_EXTS = ('jpg', 'jpeg', 'png')


class PostPanel(wx.Panel):
    def __init__(self, parent, on_done):
        super().__init__(parent)
        self.on_done = on_done

        self.status = wx.StaticText(self, label="Drop new photos in input/ to enable Next Item.")
        self.extract_button = wx.Button(self, label="Next Item >")
        self.extract_button.Bind(wx.EVT_BUTTON, self._on_next_item)
        self.extract_button.Disable()

        self.print_button = wx.Button(self, label="RePrint")
        self.print_button.Bind(wx.EVT_BUTTON, labels.print_label)

        self.sizer = wx.BoxSizer(wx.VERTICAL)
        self.sizer.Add(self.status, 0, wx.ALL, 10)
        self.sizer.Add(self.extract_button, 0, wx.ALL, 10)
        self.sizer.Add(self.print_button, 0, wx.ALL, 10)
        self.SetSizer(self.sizer)

        self._timer = wx.Timer(self)
        self.Bind(wx.EVT_TIMER, self._tick, self._timer)

    def populate(self):
        """Called by MainFrame when switching to this panel."""
        self.extract_button.Disable()
        self.status.SetLabel("Drop new photos in input/ to enable Next Item.")
        self._tick(None)
        if not self._timer.IsRunning():
            self._timer.Start(1000)

    def _tick(self, _evt):
        if self._input_has_images():
            if not self.extract_button.IsEnabled():
                self.extract_button.Enable()
                self.status.SetLabel("New photos detected — ready for next item.")
        else:
            if self.extract_button.IsEnabled():
                self.extract_button.Disable()
                self.status.SetLabel("Drop new photos in input/ to enable Next Item.")

    def _input_has_images(self) -> bool:
        for ext in _VALID_EXTS:
            for _ in INPUT_DIR.glob(f"*.{ext}"):
                return True
            for _ in INPUT_DIR.glob(f"*.{ext.upper()}"):
                return True
        return False

    def _on_next_item(self, _evt):
        if self._timer.IsRunning():
            self._timer.Stop()
        self.on_done()
