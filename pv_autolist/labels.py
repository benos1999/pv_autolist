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






     
      