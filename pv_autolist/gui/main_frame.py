"""Top-level wx.Frame holding the workflow panels in a wx.Simplebook."""

import wx
from pv_autolist.gui.online_details_panel import OnlineDetailsPanel
from pv_autolist.gui.selector_panel import SelectorFrame
from pv_autolist.gui.extractor_panel import ExtractorPanel
from pv_autolist.gui.details_panel import RetailDetailsPanel
from pv_autolist.gui.post_panel import PostPanel
from pv_autolist.gui.dictionary_dialog import DictionaryFrame

class MainFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="PV Lister", size=(600, 400))

        self.book = wx.Simplebook(self)

        self.selector_page    = SelectorFrame(self.book,        on_done=self.selector_done)
        self.extractor_page   = ExtractorPanel(self.book,       on_done=self.extract_done)
        self.online_page      = OnlineDetailsPanel(self.book,   on_done=self.details_done)
        self.retail_page      = RetailDetailsPanel(self.book,   on_done=self.details_done)
        self.post_page        = PostPanel(self.book,            on_done=self.post_done)
        self.dict_page        = DictionaryFrame(self.book,      on_done=self.dict_done)

        self.selector = self.book.GetPageCount()
        self.book.AddPage(self.selector_page, "Selector")
        self.extractor = self.book.GetPageCount()
        self.book.AddPage(self.extractor_page, "Listing")
        self.online = self.book.GetPageCount()
        self.book.AddPage(self.online_page, "Details")
        self.retail = self.book.GetPageCount()
        self.book.AddPage(self.retail_page, "Retail")
        self.post = self.book.GetPageCount()
        self.book.AddPage(self.post_page, "Post")
        self.dict = self.book.GetPageCount()
        self.book.AddPage(self.dict_page, "Dictionary")

        self.choice = None
        self.dict_return_to = self.selector
        self.book.ChangeSelection(self.selector)
        self.Show()

    def selector_done(self, choice):
        if choice == "dictionaries":
            self.dict_return_to = self.selector
            self.dict_page.populate([])
            self.book.ChangeSelection(self.dict)
            return
        self.choice = choice
        self.extractor_page.populate(choice)
        self.book.ChangeSelection(self.extractor)

    def extract_done(self, unknowns):
        if unknowns:
            self.dict_return_to = self.extractor
            self.dict_page.populate(unknowns)
            self.book.ChangeSelection(self.dict)
            return
        if self.choice == "online":
            self.online_page.populate()
            self.book.ChangeSelection(self.online)
        elif self.choice == "retail":
            self.retail_page.populate()
            self.book.ChangeSelection(self.retail)

    def dict_done(self):
        self.book.ChangeSelection(self.dict_return_to)

    def details_done(self, listing_state):
        self.post_page.populate()
        self.book.ChangeSelection(self.post)

    def post_done(self):
        self.book.ChangeSelection(self.selector)