"""Entry point.

Run with `python -m pv_autolist` from the project root. A reviewer cloning
the repo should be able to do exactly that with only a populated .env — no
edits to source (plan §Verification, bullet 1).

Should:
  1. Activate the Shopify session once via shopify_client.get_session().
     (Currently the activation happens at module-import time inside the
     `if __name__ == "__main__"` block at retail_lister.py:74-79 — see
     plan §1d.)
  2. Build wx.App() and gui.main_frame.MainFrame(), then MainLoop().
     (Currently retail_lister.py:660-663 launches PropertyExtractorFrame
     directly, bypassing the MainFrame Simplebook — plan §1e.)

This module replaces BOTH of the current `if __name__ == "__main__"` blocks
in retail_lister.py.
"""
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")

import wx
from pv_autolist.gui.main_frame import MainFrame
from pv_autolist import shopify_client

def main():
    shopify_client.get_session()        # one-time auth
    app = wx.App()                      # the event loop, not started yet
    frame = MainFrame()                 # build the widget tree
    frame.Show()                        # make the top-level window visible
    app.MainLoop()                      # block here; wx now owns the thread

if __name__ == "__main__":
    main()