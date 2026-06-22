import os

import wx

from pv_autolist.paths import PACKAGE_DIR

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
