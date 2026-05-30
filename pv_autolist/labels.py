"""Label image generation + printing.

This is the renamed, focused replacement for PV_AutolistTest.py — the
"Test" in the current filename is misleading (plan §4: "'Test' in a
filename implies a test suite. This module IS the labels-and-images
library.").

Public surface (proposed):

  create_label(
      price: str,
      size: str,
      era: str,
      notes: str,
      barcode: str,
      sku: str,
  ) -> Path
      Render the matplotlib + Code128 barcode label and save to
      FINAL_IMGS_DIR / "label.jpeg". Return the path.
      Replaces PV_AutolistTest.create_label (lines ~148-197).

  print_label(label_path: Path) -> None
      Win32 print of the label. Replaces PV_AutolistTest.print_label
      (lines ~200-219).

Plan §4 fixes to apply during the port:

  - print_label() currently draws at (0, 0, printer_size[0], 300). The
    `300` is a magic number tied to one specific label printer. Derive
    from bmp.size or accept as a parameter.

  - Barcode imports are scattered — `import barcode` + `barcode.writer
    .ImageWriter()`. Replace with `from barcode.writer import ImageWriter`
    once at the top and stop using the `barcode` module name as a runtime
    reference.

  - Drop duplicate imports — `from PIL import Image` appears three times in
    the current file. (Plan §3.)

The image-processing functions in the same file (create_image, photoroom,
make_collage) move to images.py, not here. labels.py is JUST the label
rendering and printing.
"""


import matplotlib.pyplot as plt
import matplotlib.transforms as mpl
from io import BytesIO
import win32print
import win32ui
import win32con
from PIL import Image, ImageWin
from barcode import Code128
from barcode.writer import ImageWriter
from textwrap import fill
import os


from pv_autolist.paths import FINAL_IMGS_DIR as FINAL_DIR


def create_label(price="", size="",era="", notes="", abarcode="", sku=""):
    # Set up the plot
    fig, ax = plt.subplots(figsize=(0.95,2.2))
    ax.set_axis_off()
    ax.set_xbound(0,1)
    ax.set_ybound(0,2.2)
    ax.set_xlim(0,1)
    ax.set_ylim(0,2.2)
    # Adjust positions based on available information
    y_position = 2.1
    # Add era text
    
    # Add price text
    if price:
        ax.text(0.5, y_position, chr(163) + f"{price}", ha='center', va='center', fontsize=24)
        y_position -= 0.25
   
    if size and size != "-":
        ax.text(0.5, y_position, f"Size: {size}", ha='center', va='center', fontsize=12)
        y_position -= 0.25
        
    if era and era != "-":
        ax.text(0.5, y_position, f"Era: {era}", ha='center', va='center', fontsize=12)
        y_position -= 0.3

    # Add notes text
    if notes:
        ax.text(0.5, y_position, f"Notes:\n{fill(notes,20)}", ha='center', va='center', fontsize=12)
        y_position -= 0.25

    # Generate barcode image and paste onto plot
    if abarcode:
        barcode_image = Code128(abarcode, writer=ImageWriter()).render(writer_options={"text_distance": 0, "font_size": 0, "module_height": 2, "quiet_zone":0})
    #    #Image.open(barcode_image).save('barcodeeee')
        ax.imshow(barcode_image, aspect='equal', extent=(0, 1, 1, 0.3))

    # Add SKU text
    if sku:
        ax.text(0.5, 0.25, f"SKU: {sku}", ha='center', va='center', fontsize=10,wrap="True")

    # Save plot to a bytes buffer
    buffer = BytesIO()
    plt.savefig(os.path.join(FINAL_DIR, 'label.jpeg'), format='JPEG', dpi=300,bbox_inches="tight")#, bbox_inches=mpl.Bbox([[0,0],[1,2.25]]))

    # Reset buffer pointer to beginning and return buffer
    buffer.seek(0)
    plt.clf()  # Clear the plot

    return buffer


def print_label():

        printer_name = win32print.GetDefaultPrinter()
        file_name = os.path.join(FINAL_DIR, 'label.jpeg')
 
        hDC = win32ui.CreateDC()
        hDC.CreatePrinterDC(printer_name)
        printer_size = hDC.GetDeviceCaps(win32con.PHYSICALWIDTH),hDC.GetDeviceCaps(win32con.PHYSICALHEIGHT)
        print([win32con.PHYSICALWIDTH,win32con.PHYSICALHEIGHT])
        bmp = Image.open(file_name)
        bmp = bmp.rotate(90,expand=True)

        hDC.StartDoc(file_name)
        hDC.StartPage()

        dib = ImageWin.Dib(bmp)
        dib.draw(hDC.GetHandleOutput(), (0,0,printer_size[0],printer_size[1]))
        hDC.EndPage()
        hDC.EndDoc()
        hDC.DeleteDC()     






     
      