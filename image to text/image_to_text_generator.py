from tkinter import Tk
from tkinter.filedialog import askopenfilename
from PIL import Image
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Hide the root Tkinter window
Tk().withdraw()

# Open file dialog
file_path = askopenfilename(
    title="Select an image",
    filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff *.gif")]
)

if file_path:
    image = Image.open(file_path)
    text = pytesseract.image_to_string(image)

    # Replace newlines and multiple spaces with a single space
    clean_text = re.sub(r'\s+', ' ', text).strip()

    print(clean_text)
else:
    print("No file selected.")