print("🚀 AI Plagiarism Tool - Text Extractor Running")

from PyPDF2 import PdfReader
import docx
import pytesseract
from pdf2image import convert_from_path
from PIL import Image

# ✅ Tesseract path (already correct for you)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# ---------------- PDF (Normal) ----------------
def read_pdf(file_path):
    print("📄 Trying normal PDF extraction...")
    reader = PdfReader(file_path)
    text = ""

    for i, page in enumerate(reader.pages):
        print(f"➡️ Reading page {i+1}...")
        page_text = page.extract_text()

        if page_text:
            text += page_text
        else:
            print(f"⚠️ No text found on page {i+1}")

    return text


# ---------------- OCR for Scanned PDF ----------------
def read_scanned_pdf(file_path):
    print("⚠️ Using OCR for scanned PDF...")

    try:
        images = convert_from_path(file_path)
    except Exception as e:
        print("❌ Poppler not installed or not configured")
        raise e

    text = ""

    for i, image in enumerate(images):
        print(f"🔍 OCR processing page {i+1}...")
        text += pytesseract.image_to_string(image)

    return text


# ---------------- IMAGE OCR ----------------
def read_image(file_path):
    print("🖼️ Reading image with OCR...")
    image = Image.open(file_path)
    text = pytesseract.image_to_string(image)
    return text


# ---------------- DOCX ----------------
def read_docx(file_path):
    print("📄 Reading DOCX file...")
    doc = docx.Document(file_path)
    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


# ---------------- TXT ----------------
def read_txt(file_path):
    print("📄 Reading TXT file...")
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


# ---------------- MAIN EXTRACTOR ----------------
def extract_text(file_path):
    if file_path.endswith(".pdf"):
        text = read_pdf(file_path)

        # If too little text → OCR
        if len(text.strip()) < 50:
            text = read_scanned_pdf(file_path)

        return text

    elif file_path.endswith(".docx"):
        return read_docx(file_path)

    elif file_path.endswith(".txt"):
        return read_txt(file_path)

    elif file_path.endswith((".png", ".jpg", ".jpeg")):
        return read_image(file_path)

    else:
        return "❌ Unsupported file format"


# ---------------- TEST ----------------
if __name__ == "__main__":
    file = "sample.png"   # ✅ your image file

    text = extract_text(file)

    print("\n📊 Extracted Text Length:", len(text))
    print("\n📌 Preview:\n", text[:500])

    # Save full output
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print("\n✅ Full text saved to output.txt")