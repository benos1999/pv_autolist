"""Page 1: title input -> extract tags -> Next."""
import wx

from pv_autolist import processing
from pv_autolist.tagging import find_unknown_properties, on_extract

class ExtractorPanel(wx.Panel):
    def __init__(self, parent, on_done):
        super().__init__(parent)
        self.on_done = on_done

        # Create a text box for the input string
        self.input_text = wx.TextCtrl(self, size=(200, -1))

        # Create a button to extract the properties
        self.extract_button = wx.Button(self, label="Extract")

        #create next page button
        self.next_button = wx.Button(self, label="Next >>")
        self.next_button.Bind(wx.EVT_BUTTON, self._on_next)

        # Create text controls to display the extracted properties
        self.color_text = wx.TextCtrl(self, size=(200, -1))
        self.brand_text = wx.TextCtrl(self, size=(200, -1))
        self.type_text = wx.TextCtrl(self, size=(200, -1))
        self.feature_text = wx.TextCtrl(self, size=(200, -1))
        self.size_text = wx.TextCtrl(self, size=(200, -1))
       
        #Add sizer
        self.sizer = wx.BoxSizer(wx.VERTICAL)
        self.sizer.Add(self.input_text, 0, wx.ALL, 10)
        self.sizer.Add(self.extract_button, 0, wx.ALL, 10)

        for new_sizer in [(self.color_text, 'Colour'), 
                          (self.brand_text, 'Brand'), 
                          (self.feature_text, 'Feature'), 
                          (self.type_text, 'Type'), 
                          (self.size_text, 'Size')]:
            
            self.sizer.Add(wx.StaticText(self, label=new_sizer[1]))
            self.sizer.Add(new_sizer[0], 0, wx.ALL, 10)

        self.sizer.Add(self.next_button, 0, wx.ALL, 10)
        self.SetSizer(self.sizer) 
        self.SetSize((800,700))
        self.SetPosition(wx.Point(0, 0))

        extract_fields = {
            'Title':   ['title',   self.input_text,   False],
            'colors':  ['colour',  self.color_text,   True],
            'brands':  ['brand',   self.brand_text,   True],
            'feature': ['feature', self.feature_text, True],
            'types':   ['type',    self.type_text,    False],
            'sizes':   ['size',    self.size_text,    False],
        }
        self.extract_button.Bind(wx.EVT_BUTTON, lambda evt: on_extract(extract_fields))

    def _on_next(self, evt):
        field_values = {
            'colors':  [s.strip() for s in self.color_text.GetValue().split('/') if s.strip()],
            'brands':  [s.strip() for s in self.brand_text.GetValue().split('/') if s.strip()],
            'feature': [s.strip() for s in self.feature_text.GetValue().split('/') if s.strip()],
            'types':   self.type_text.GetValue().strip(),
            'sizes':   self.size_text.GetValue().strip(),
        }
        unknowns = find_unknown_properties(field_values)
        self.on_done(unknowns)

    def populate(self, mode):
        self.input_text.SetValue("")
        for ctrl in (self.color_text, self.brand_text, self.type_text,
                     self.feature_text, self.size_text):
            ctrl.SetValue("")
        processing.kick_off(mode)
                   