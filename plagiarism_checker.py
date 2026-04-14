import os
from PyPDF2 import PdfReader
from docx import Document
from pdf2image import convert_from_path
import pytesseract
from PIL import Image

print("🚀 AI Plagiarism Tool - Text Extractor Running")


# 🔹 SET YOUR TESSERACT PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\WIN 10\Downloads\5.5.2 source code\tesseract.exe"


# 📄 READ PDF (text-based)
def read_pdf(file_path):
    text = ""
    reader = PdfReader(file_path)

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# 🖼️ READ SCANNED PDF (OCR)
def read_scanned_pdf(file_path):
    text = ""
    images = convert_from_path(file_path)

    for img in images:
        text += pytesseract.image_to_string(img)

    return text


# 📝 READ TXT
def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


# 📘 READ WORD (.docx)
def read_docx(file_path):
    doc = Document(file_path)
    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


# 🖼️ READ IMAGE (OCR)
def read_image(file_path):
    img = Image.open(file_path)
    return pytesseract.image_to_string(img)


# 🚀 MAIN FUNCTION
def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    print(f"📂 Processing file: {file_path}")

    if ext == ".pdf":
        text = read_pdf(file_path)

        # If empty → try OCR
        if len(text.strip()) < 50:
            print("⚠️ PDF seems scanned → using OCR...")
            text = read_scanned_pdf(file_path)

        return text

    elif ext == ".txt":
        return read_txt(file_path)

    elif ext == ".docx":
        return read_docx(file_path)

    elif ext in [".png", ".jpg", ".jpeg"]:
        return read_image(file_path)

    else:
        return "❌ Unsupported file format"