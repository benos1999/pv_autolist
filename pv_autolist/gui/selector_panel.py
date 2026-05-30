"""Page 1: title input → extract tags → confirm/edit → Next.

Class: ExtractorPanel(wx.Panel)

Replaces retail_lister.PropertyExtractorFrame (lines ~82-228).

Key changes from the current code:

  - Subclass wx.Panel, not wx.Frame. The current class is a frame, which
    is why MainFrame's Simplebook is broken (plan §1e: "wx.Frame cannot be
    a Simplebook page").
    Note: a recent linter edit already changed retail_lister's class to
    `class PropertyExtractorFrame(wx.Panel)` — keep that direction here.

  - Do not load JSON dicts inline. Call tagging.load_dicts() and
    tagging.extract_tags() — the panel only renders inputs/outputs.

  - On Next, push the resulting ListingState into MainFrame (via a
    callback or a shared state object) and ask MainFrame to switch pages.
    Do NOT write title_tags.json. The current code uses that file as IPC
    between frames (plan §2: "JSON files as IPC between frames. That's
    just shared state — pass it through the constructor.").

  - Drop the dead `func="a"` parameter on event handlers (plan §3).

  - Use isinstance(value, list), not `type(value) == list` (plan §3).
"""
import os

import wx

from pv_autolist.paths import PACKAGE_DIR

### The ExtractorPanel is responsible for rendering the title input box, the "Extract" button, and the text controls to display the extracted properties (color, brand, type, feature, size). When the user clicks "Extract", 
# it calls on_extract() with the input text and the text controls to populate. When the user clicks "Next", it calls self.on_done(None) to signal completion and switch to the next panel (DetailsPanel), which will handle displaying the details form and posting to Shopify.

class SelectorFrame(wx.Panel):
    def __init__(self, parent, on_done):
        super().__init__(parent)
        self.on_done = on_done

        self.credentials_button = wx.Button(self, label="Edit Credentials")
        self.credentials_button.Bind(wx.EVT_BUTTON, self.on_edit_credentials)

        self.dictionaries_button = wx.Button(self, label="Edit Dictionaries")
        self.dictionaries_button.Bind(wx.EVT_BUTTON, lambda evt: self.on_done("dictionaries"))

        self.online_button = wx.Button(self, label="List Online")
        self.online_button.Bind(wx.EVT_BUTTON, lambda evt: self.on_done("online"))

        self.retail_button = wx.Button(self, label="List for Retail")
        self.retail_button.Bind(wx.EVT_BUTTON, lambda evt: self.on_done("retail"))

        # Create text controls to display the extracted properties
        
       
        #Add sizer
        self.ver_sizer = wx.BoxSizer(wx.VERTICAL)
        
        self.hor_sizer_1 = wx.BoxSizer(wx.HORIZONTAL)
        self.hor_sizer_1.Add(self.credentials_button, 0, wx.ALL, 10)
        self.hor_sizer_1.Add(self.dictionaries_button, 0, wx.ALL, 10)

        self.hor_sizer_2 = wx.BoxSizer(wx.HORIZONTAL)
        self.hor_sizer_2.Add(self.online_button, 0, wx.ALL, 10) 
        self.hor_sizer_2.Add(self.retail_button, 0, wx.ALL, 10)
        
        self.ver_sizer.Add(self.hor_sizer_1, 0, wx.ALL, 10)
        self.ver_sizer.Add(self.hor_sizer_2, 0, wx.ALL, 10)

        self.SetSizer(self.ver_sizer)
        self.SetSize((800, 700))
        self.SetPosition(wx.Point(0, 0))

    def on_edit_credentials(self, event):
        env_path = PACKAGE_DIR / ".env"
        if not env_path.exists():
            env_path.touch()
        os.startfile(str(env_path))
