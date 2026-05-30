"""Dictionary editor panel.

Two modes:

- Mid-flow: launched by MainFrame.extract_done when find_unknown_properties
  returns one or more (category, value) pairs. The user attaches each unknown
  to a canonical in the corresponding dict, or skips it.

- Free-form: launched from SelectorFrame's "Edit Dictionaries" button. Empty
  queue; user adds whatever they want, hits Done to return.

Both modes share the same UI; `populate(queue)` toggles which buttons make
sense. The Open-in-Notepad button always opens whatever the category combo
currently has selected.
"""

import os

import wx

from pv_autolist.paths import DICTS_DIR
from pv_autolist.tagging import add_synonym, find_conflict

_CATEGORIES = ('brands', 'colors', 'types', 'feature', 'sizes')


class DictionaryFrame(wx.Panel):
    def __init__(self, parent, on_done):
        super().__init__(parent)
        self.on_done = on_done
        self.queue: list[tuple[str, str]] = []

        self.progress = wx.StaticText(self, label="")
        self.category = wx.ComboBox(
            self, value='brands', choices=list(_CATEGORIES), style=wx.CB_READONLY
        )
        self.shortcuts = wx.TextCtrl(self, size=(300, -1))
        self.print_word = wx.TextCtrl(self, size=(300, -1))
        self.status = wx.StaticText(self, label="")

        self.add_button = wx.Button(self, label="Add Shortcut")
        self.open_button = wx.Button(self, label="Open in Notepad")
        self.skip_button = wx.Button(self, label="Skip")
        self.done_button = wx.Button(self, label="Done")

        self.add_button.Bind(wx.EVT_BUTTON, self.on_add)
        self.open_button.Bind(wx.EVT_BUTTON, self.on_open_in_notepad)
        self.skip_button.Bind(wx.EVT_BUTTON, lambda evt: self._advance())
        self.done_button.Bind(wx.EVT_BUTTON, lambda evt: self.on_done())

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.progress, 0, wx.ALL, 10)
        sizer.Add(wx.StaticText(self, label="Category"), 0, wx.LEFT | wx.TOP, 10)
        sizer.Add(self.category, 0, wx.ALL, 10)
        sizer.Add(wx.StaticText(self, label="Shortcuts (space-separated)"), 0, wx.LEFT | wx.TOP, 10)
        sizer.Add(self.shortcuts, 0, wx.ALL, 10)
        sizer.Add(wx.StaticText(self, label="Print Word (canonical)"), 0, wx.LEFT | wx.TOP, 10)
        sizer.Add(self.print_word, 0, wx.ALL, 10)

        button_row = wx.BoxSizer(wx.HORIZONTAL)
        button_row.Add(self.add_button, 0, wx.ALL, 10)
        button_row.Add(self.open_button, 0, wx.ALL, 10)
        button_row.Add(self.skip_button, 0, wx.ALL, 10)
        button_row.Add(self.done_button, 0, wx.ALL, 10)
        sizer.Add(button_row)

        sizer.Add(wx.StaticText(self, label="Status"), 0, wx.LEFT | wx.TOP, 10)
        sizer.Add(self.status, 0, wx.ALL, 10)
        self.SetSizer(sizer)

    def populate(self, queue):
        """`queue` is a list of (category, value) tuples — or [] for free-form."""
        self.queue = list(queue)
        self.status.SetLabel("")
        if self.queue:
            self._show_head()
            self.skip_button.Show()
        else:
            self.progress.SetLabel("Free-form edit — add entries and click Done.")
            self.shortcuts.SetValue("")
            self.print_word.SetValue("")
            self.skip_button.Hide()
        self.Layout()

    def _show_head(self):
        category, word = self.queue[0]
        total = len(self.queue)
        self.progress.SetLabel(f"Unknown 1/{total}: {category} = '{word}'")
        if category in _CATEGORIES:
            self.category.SetValue(category)
        self.shortcuts.SetValue(word.lower())
        self.print_word.SetValue(word)

    def on_add(self, event):
        category = self.category.GetValue()
        canonical = self.print_word.GetValue().strip()
        synonyms = [s.lower() for s in self.shortcuts.GetValue().split() if s]
        if not canonical or not synonyms:
            self.status.SetLabel("Need both a canonical word and at least one shortcut")
            return
        for s in synonyms:
            conflict = find_conflict(s)
            if conflict and (conflict[0] != category or conflict[1] != canonical):
                self.status.SetLabel(
                    f"'{s}' is already attached to {conflict[1]} in {conflict[0]}.json"
                )
                return
        add_synonym(category, canonical, synonyms)
        self.status.SetLabel(f"Added {synonyms} -> {canonical} in {category}.json")
        if self.queue:
            self._advance()

    def _advance(self):
        if self.queue:
            self.queue.pop(0)
        if self.queue:
            self._show_head()
        else:
            self.on_done()

    def on_open_in_notepad(self, event):
        category = self.category.GetValue()
        path = DICTS_DIR / f"{category}.json"
        os.startfile(str(path))
        self.status.SetLabel(f"Opened {category}.json in default editor")
