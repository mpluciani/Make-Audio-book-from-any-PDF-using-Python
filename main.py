import pyttsx3
from PyPDF2 import PdfReader
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# Hide the root window and show only the file picker dialog.
root = Tk()
root.withdraw()

book = askopenfilename(filetypes=[("PDF files", "*.pdf")])
if not book:
    raise SystemExit("No PDF selected.")

pdf_reader = PdfReader(book)
player = pyttsx3.init()

for page in pdf_reader.pages:
    text = page.extract_text() or ""
    if text.strip():
        player.say(text)

player.runAndWait()
