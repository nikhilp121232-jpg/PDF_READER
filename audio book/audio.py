import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

book = askopenfilename()

reader = PyPDF2.PdfReader(book)
pages = len(reader.pages)

speaker = pyttsx3.init()

for num in range(pages):
    page = reader.pages[num]
    text = page.extract_text()
    speaker.say(text)

speaker.runAndWait()
